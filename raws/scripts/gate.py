"""Apply a proposal, decide by strict validation improvement, record the audit.

Example:
  python raws/scripts/gate.py --iter 1 --proposal runs/proposal.json \
      --r-val 0.75 --r-best 0.5
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from common import (accept_commit, append_impact, apply_proposal, commit_base,
                    ensure_active_repo, rollback, skill_diff)


def decide(iteration: int, proposal: dict, r_val: float | None, r_best: float | None) -> dict:
    action = proposal.get("action", "no_action")
    if action == "no_action":
        append_impact(iteration, proposal, None, False, "", r_best)
        return {"action": "no_action", "accepted": False, "r_best": r_best}

    ensure_active_repo()
    commit_base(iteration)
    diff = ""
    try:
        apply_proposal(proposal)
        diff = skill_diff()
        accepted = r_val is not None and r_best is not None and r_val > r_best
        if accepted:
            accept_commit(iteration, r_val)
        else:
            rollback()
    except Exception as exc:
        rollback()
        diff = f"apply failed: {exc}"
        accepted = False

    append_impact(iteration, proposal, r_val, accepted, diff, r_best)
    return {"action": action, "accepted": accepted, "r_val": r_val,
            "r_best": r_val if accepted else r_best, "diff": diff}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--iter", type=int, required=True)
    parser.add_argument("--proposal", type=Path, required=True)
    parser.add_argument("--r-val", type=float)
    parser.add_argument("--r-best", type=float)
    args = parser.parse_args()

    proposal = json.loads(args.proposal.read_text(encoding="utf-8"))
    print(json.dumps(decide(args.iter, proposal, args.r_val, args.r_best),
                     indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
