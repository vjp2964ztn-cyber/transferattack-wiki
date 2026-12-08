"""Shared helpers for the WikiSkill evolution harness.

The main repository is never modified by the loop. Rollouts run in git
worktrees; only raws/, skills/active/ and wiki/agent/ persist.
"""
from __future__ import annotations

import json
import shlex
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RAWS = REPO / "raws"
ACTIVE = REPO / "skills" / "active"
EVOL_WIKI = REPO / "wiki" / "agent"
STATE = RAWS / "state.json"


def load_tasks(split: str) -> list[dict]:
    path = RAWS / "tasks" / split / "tasks.json"
    return json.loads(path.read_text(encoding="utf-8"))


def load_state() -> dict:
    if STATE.exists():
        return json.loads(STATE.read_text(encoding="utf-8"))
    return {"baseline": None, "r_best": None, "next_iter": 1, "history": []}


def save_state(state: dict) -> None:
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def git_active(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ACTIVE, capture_output=True, text=True, check=check)


def ensure_active_repo() -> None:
    ACTIVE.mkdir(parents=True, exist_ok=True)
    if (ACTIVE / ".git").exists():
        return
    subprocess.run(["git", "init", "-q"], cwd=ACTIVE, check=True)
    git_active("config", "user.email", "wikiskill@local")
    git_active("config", "user.name", "wikiskill")
    git_active("commit", "-q", "--allow-empty", "-m", "S0: empty skill set")


def commit_base(iteration: int) -> None:
    ensure_active_repo()
    git_active("add", "-A")
    git_active("commit", "-q", "--allow-empty", "-m", f"base iter-{iteration:02d}")


def apply_proposal(proposal: dict) -> str:
    """Apply an atomic create/patch proposal to skills/active/."""
    ensure_active_repo()
    action = proposal.get("action")
    if action == "no_action":
        return "no_action"
    name = proposal["name"]
    if "/" in name or name in {".", ".."}:
        raise ValueError(f"unsafe skill name: {name!r}")
    dest = ACTIVE / name
    if action == "create":
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "SKILL.md").write_text(proposal["skill_md"], encoding="utf-8")
        if proposal.get("purpose_md"):
            (dest / "PURPOSE.md").write_text(proposal["purpose_md"], encoding="utf-8")
        return f"create {name}"
    if action == "patch":
        target = dest / proposal.get("file", "SKILL.md")
        content = target.read_text(encoding="utf-8")
        for edit in proposal["edits"]:
            op = edit["op"]
            needle = edit["target"]
            if needle not in content:
                raise ValueError(f"patch target not found in {name}: {needle[:60]!r}")
            if op == "replace":
                content = content.replace(needle, edit["content"], 1)
            elif op == "append":
                content += "\n" + edit["content"]
            elif op == "insert_after":
                content = content.replace(needle, needle + "\n" + edit["content"], 1)
            else:
                raise ValueError(f"unknown patch op {op!r}")
        target.write_text(content, encoding="utf-8")
        return f"patch {name}"
    raise ValueError(f"unknown proposal action {action!r}")


def rollback() -> None:
    ensure_active_repo()
    git_active("reset", "--hard", "-q")
    git_active("clean", "-fd", "-q")


def accept_commit(iteration: int, r_val: float) -> None:
    git_active("add", "-A")
    git_active("commit", "-q", "-m", f"accept iter-{iteration:02d} R={r_val}")


def skill_diff() -> str:
    ensure_active_repo()
    return git_active("diff", check=False).stdout


def write_trace(iteration: int, split: str, task_id: str, meta: dict, transcript: Path | None = None) -> Path:
    """Traces are immutable: an existing path is never overwritten."""
    folder = RAWS / "traces" / f"iter-{iteration:02d}" / split
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{task_id}.jsonl"
    if path.exists():
        raise FileExistsError(f"trace already exists: {path}")
    record = {"at": datetime.now(timezone.utc).isoformat(), **meta}
    lines = [json.dumps(record, ensure_ascii=False)]
    if transcript and transcript.exists():
        lines.extend(transcript.read_text(encoding="utf-8", errors="replace").splitlines())
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def append_impact(iteration: int, proposal: dict, r_val: float | None,
                  accepted: bool, diff: str, r_best: float | None) -> None:
    EVOL_WIKI.mkdir(parents=True, exist_ok=True)
    path = EVOL_WIKI / "skill-impact.md"
    verdict = "ACCEPTED" if accepted else "REJECTED"
    action = proposal.get("action", "no_action")
    if action == "no_action":
        block = (f"\n### iter-{iteration:02d} — no_action\n\n"
                 "No validation run; proposal declined. R_best unchanged.\n")
    else:
        block = (f"\n### iter-{iteration:02d} — {verdict} "
                 f"(R_val={r_val}, R_best={r_best})\n\n"
                 f"Proposal: {action} `{proposal.get('name', '?')}`\n\n"
                 "Full proposal content:\n\n```json\n"
                 + json.dumps(proposal, indent=2, ensure_ascii=False)
                 + "\n```\n")
        if diff.strip():
            block += "\nUnified diff:\n\n```diff\n" + diff.strip() + "\n```\n"
        block += ("\nValidation: R_val > R_best, accepted and committed.\n" if accepted
                  else "\nValidation: R_val <= R_best, skills rolled back; wiki retained.\n")
    with path.open("a", encoding="utf-8") as fh:
        fh.write(block)


def snapshot_path(iteration: int, task_id: str) -> Path:
    return RAWS / "runs" / f"iter-{iteration:02d}" / task_id


def snapshot(task_id: str, iteration: int) -> Path:
    """Fresh worktree from HEAD. Stale deliverables cannot fake a score."""
    dest = snapshot_path(iteration, task_id)
    if dest.exists():
        shutil.rmtree(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(
        ["git", "worktree", "add", "--detach", str(dest), "HEAD"],
        cwd=REPO, capture_output=True, text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"worktree add failed: {result.stderr.strip()}")
    if ACTIVE.exists():
        target = dest / "skills" / "active"
        target.mkdir(parents=True, exist_ok=True)
        for item in ACTIVE.iterdir():
            if item.name == ".git":
                continue
            out = target / item.name
            if item.is_dir():
                shutil.copytree(item, out, dirs_exist_ok=True)
            else:
                shutil.copy2(item, out)
    return dest


def cleanup_snapshot(dest: Path) -> None:
    subprocess.run(
        ["git", "worktree", "remove", "--force", str(dest)],
        cwd=REPO, capture_output=True, text=True,
    )


def grade(task: dict, workdir: Path) -> float:
    for command in task.get("grader", {}).get("commands", []):
        result = subprocess.run(shlex.split(command), cwd=workdir, capture_output=True, text=True)
        if result.returncode != 0:
            return 0.0
    return 1.0


def run_split(iteration: int, split: str, agent_cmd: str | None = None) -> tuple[float, list[dict]]:
    results = []
    for task in load_tasks(split):
        workdir = snapshot(task["id"], iteration)
        try:
            if agent_cmd:
                command = shlex.split(agent_cmd.replace("{prompt}", task["prompt"]))
                subprocess.run(command, cwd=workdir, capture_output=True, text=True)
            score = grade(task, workdir)
        finally:
            cleanup_snapshot(workdir)
        meta = {"task_id": task["id"], "split": split, "iter": iteration,
                "title": task["title"], "score": score}
        write_trace(iteration, split, task["id"], meta)
        results.append(meta)
    mean = round(sum(r["score"] for r in results) / len(results), 4) if results else 0.0
    return mean, results
