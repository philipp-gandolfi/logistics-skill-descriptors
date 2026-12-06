"""Command line: logistics-rsd demo | validate FILE.csv."""

from __future__ import annotations

import argparse
from pathlib import Path

from logistics_rsd import __version__
from logistics_rsd.rsd import bundled, read, validate


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="logistics-rsd")
    parser.add_argument("--version", action="version", version=f"logistics-rsd {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("demo", help="list and validate the bundled RSDs")
    v = sub.add_parser("validate", help="validate an OSMT batch-import CSV")
    v.add_argument("path", type=Path)
    args = parser.parse_args(argv)
    path = args.path if args.command == "validate" else bundled()
    header, rows = read(path)
    if args.command == "demo":
        for r in rows:
            print(f"{r['O*NET Job Codes']:<12}{r['Categories']:<26}{r['RSD Name']}")
    problems = validate(header, rows)
    for p in problems:
        print(f"PROBLEM {p}")
    print(f"{len(rows)} skills, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
