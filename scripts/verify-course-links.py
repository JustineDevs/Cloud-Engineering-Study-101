#!/usr/bin/env python3
"""Check local Markdown links in course documentation."""

from __future__ import annotations

import re
import sys
from pathlib import Path


LINK = re.compile(r"\]\(([^)#]+)")


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    missing: list[str] = []
    checked = 0
    for path in root.rglob("*.md"):
        if any(part in {".git", "node_modules", ".omx", ".agents"} for part in path.parts):
            continue
        checked += 1
        for target in LINK.findall(path.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "#", "mailto:")) or "<" in target or ">" in target:
                continue
            if not (path.parent / target).resolve().exists():
                missing.append(f"{path.relative_to(root)} -> {target}")
    if missing:
        print("Missing local links:")
        print("\n".join(missing))
        return 1
    print(f"PASS: checked {checked} Markdown files; no missing local links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
