#!/usr/bin/env python3
"""Report whether the newest matching backup file is fresh enough.

Read-only: this script does not create, modify, delete or verify backups.
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", required=True, help="Backup directory to inspect")
    parser.add_argument("--max-age-hours", type=float, default=30.0)
    parser.add_argument("--pattern", default="vzdump-*", help="Filename glob")
    args = parser.parse_args()

    directory = Path(args.directory).expanduser()
    if args.max_age_hours <= 0:
        parser.error("--max-age-hours must be greater than zero")
    if not directory.is_dir():
        print(f"ERROR: backup directory does not exist or is not a directory: {directory}", file=sys.stderr)
        return 2

    candidates = [p for p in directory.glob(args.pattern) if p.is_file()]
    if not candidates:
        print(f"ERROR: no files matching {args.pattern!r} in {directory}", file=sys.stderr)
        return 2

    latest = max(candidates, key=lambda p: p.stat().st_mtime)
    modified = datetime.fromtimestamp(latest.stat().st_mtime, tz=timezone.utc)
    age_hours = (datetime.now(timezone.utc) - modified).total_seconds() / 3600

    print(f"Latest matching file: {latest.name}")
    print(f"Last modified (UTC):  {modified.isoformat(timespec='seconds')}")
    print(f"Age:                  {age_hours:.1f} hours")
    print(f"Maximum allowed age:  {args.max_age_hours:.1f} hours")

    if age_hours > args.max_age_hours:
        print("STATUS: STALE")
        return 1

    print("STATUS: FRESH (file age only; restore validity not checked)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
