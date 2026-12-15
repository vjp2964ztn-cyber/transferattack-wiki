"""Write one immutable trace record.

Example:
  python raws/scripts/trace.py --iter 1 --split train --task-id demo --score 0 \
      --transcript raws/runs/iter-01/demo/session.jsonl
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from common import write_trace


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--iter", type=int, required=True)
    parser.add_argument("--split", choices=("train", "val"), required=True)
    parser.add_argument("--task-id", required=True)
    parser.add_argument("--score", type=float, required=True)
    parser.add_argument("--transcript", type=Path)
    parser.add_argument("--meta", default="{}", help="extra JSON metadata")
    args = parser.parse_args()

    meta = json.loads(args.meta)
    meta.update({"task_id": args.task_id, "split": args.split, "iter": args.iter, "score": args.score})
    path = write_trace(args.iter, args.split, args.task_id, meta, args.transcript)
    print(path.relative_to(path.parents[3]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
