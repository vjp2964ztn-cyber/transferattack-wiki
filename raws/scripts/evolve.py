"""Four-step WikiSkill loop for this repository.

  python raws/scripts/evolve.py baseline
  python raws/scripts/evolve.py run-iter --iter 1 --proposal path.json
  python raws/scripts/evolve.py status

Without --agent-cmd the harness runs graders on fresh worktrees only; no
model is invoked and no score is fabricated. Supply a command template with
{prompt} to plug in a real agent, e.g.
  --agent-cmd 'claude -p {prompt}'
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from common import load_state, rollback, run_split, save_state
from gate import decide


def baseline(agent_cmd: str | None) -> dict:
    state = load_state()
    score, results = run_split(0, "val", agent_cmd)
    state["baseline"] = score
    state["r_best"] = score
    state["next_iter"] = 1
    save_state(state)
    return {"baseline": score, "r_best": score, "tasks": results}


def run_iteration(iteration: int, proposal_path: Path | None, agent_cmd: str | None) -> dict:
    state = load_state()
    r_best = state["r_best"]
    if r_best is None:
        raise RuntimeError("run baseline first")

    train_score, train_results = run_split(iteration, "train", agent_cmd)
    if proposal_path is None:
        return {"iter": iteration, "train": train_score,
                "proposal": "no_action", "r_best": r_best}

    proposal = json.loads(proposal_path.read_text(encoding="utf-8"))
    if proposal.get("action") == "no_action":
        decision = decide(iteration, proposal, None, r_best)
    else:
        from common import apply_proposal, commit_base
        commit_base(iteration)
        apply_proposal(proposal)
        try:
            r_val, _ = run_split(iteration, "val", agent_cmd)
        finally:
            rollback()
        decision = decide(iteration, proposal, r_val, r_best)
        if decision["accepted"]:
            r_best = r_val

    state["r_best"] = r_best
    state["next_iter"] = iteration + 1
    state["history"].append({"iter": iteration, "train": train_score,
                             "decision": {k: v for k, v in decision.items() if k != "diff"}})
    save_state(state)
    return {"iter": iteration, "train": train_score, "r_best": r_best, "decision": decision}


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)

    p_base = sub.add_parser("baseline")
    p_base.add_argument("--agent-cmd")

    p_iter = sub.add_parser("run-iter")
    p_iter.add_argument("--iter", type=int, required=True)
    p_iter.add_argument("--proposal", type=Path)
    p_iter.add_argument("--agent-cmd")

    sub.add_parser("status")

    args = parser.parse_args()
    if args.command == "baseline":
        out = baseline(args.agent_cmd)
    elif args.command == "run-iter":
        out = run_iteration(args.iter, args.proposal, args.agent_cmd)
    else:
        out = load_state()
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
