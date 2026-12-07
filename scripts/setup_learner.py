#!/usr/bin/env python3
"""Create a clean learner workspace from a small YAML-like config file."""

from __future__ import annotations

import argparse
import shutil
from datetime import date
from pathlib import Path

from generate_calendar import build_calendar


def read_config(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--force", action="store_true", help="replace only the generated learner workspace")
    args = parser.parse_args()
    if args.output.exists() and any(args.output.iterdir()) and not args.force:
        parser.error(f"output is not empty: {args.output}; use --force only for a generated workspace")
    args.output.mkdir(parents=True, exist_ok=True)
    config = read_config(args.config)
    name = config.get("learner_name") or "Learner"
    start_date = config.get("start_date")
    timezone = config.get("timezone", "Asia/Manila")
    notes = args.output / "notes" / "check-ins"
    progress = args.output / "progress"
    calendar = args.output / "calendar"
    notes.mkdir(parents=True, exist_ok=True)
    progress.mkdir(parents=True, exist_ok=True)
    calendar.mkdir(parents=True, exist_ok=True)
    template = Path(__file__).resolve().parents[1] / "notes" / "check-ins" / "TEMPLATE.md"
    shutil.copy2(template, notes / "TEMPLATE.md")
    (args.output / "README.md").write_text(
        f"# {name}'s Cloud Engineering 101 workspace\n\n"
        "This folder stores personal progress. The course materials remain in the template repository.\n\n"
        "Start with Module 00, copy the check-in template after each session, and keep credentials out of Git.\n",
        encoding="utf-8",
    )
    (progress / "README.md").write_text(
        "# Progress\n\nRecord completed modules, evidence links, and open questions here.\n",
        encoding="utf-8",
    )
    if start_date:
        output = calendar / "cloud-engineering-101.ics"
        output.write_text(
            build_calendar(date.fromisoformat(start_date), 90, "Cloud Engineering 101", timezone),
            encoding="utf-8",
        )
        print(f"Wrote calendar to {output}")
    else:
        print("No start_date was provided; calendar was not generated")
    print(f"Created learner workspace at {args.output}")


if __name__ == "__main__":
    main()
