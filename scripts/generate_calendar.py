#!/usr/bin/env python3
"""Generate a dated study calendar from a learner start date."""

from __future__ import annotations

import argparse
import uuid
from datetime import UTC, date, datetime, time, timedelta
from pathlib import Path


def escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def build_calendar(start: date, days: int, title: str, timezone: str) -> str:
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Cloud Engineering 101//Study Schedule//EN",
        "CALSCALE:GREGORIAN",
        f"X-WR-TIMEZONE:{timezone}",
    ]
    for offset in range(days):
        day = start + timedelta(days=offset)
        duration = 90 if day.weekday() < 5 else (120 if day.weekday() == 5 else 75)
        start_at = datetime.combine(day, time(19, 0))
        end_at = start_at + timedelta(minutes=duration)
        week = offset // 7 + 1
        session = offset % 7 + 1
        lines.extend(
            [
                "BEGIN:VEVENT",
                f"UID:{uuid.uuid4()}@cloud-engineering-101",
                f"DTSTAMP:{datetime.now(UTC):%Y%m%dT%H%M%SZ}",
                f"DTSTART;TZID={timezone}:{start_at:%Y%m%dT%H%M%S}",
                f"DTEND;TZID={timezone}:{end_at:%Y%m%dT%H%M%S}",
                f"SUMMARY:{escape(title)} - Week {week}, Session {session}",
                f"DESCRIPTION:{escape('Learn one concept, practice it, verify the result, and record a check-in.')}",
                "END:VEVENT",
            ]
        )
    lines.append("END:VCALENDAR")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-date", required=True, help="First study date in YYYY-MM-DD format")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--timezone", default="Asia/Manila")
    parser.add_argument("--title", default="Cloud Engineering 101")
    parser.add_argument("--days", type=int, default=90)
    args = parser.parse_args()
    if args.days < 1:
        parser.error("--days must be positive")
    start = date.fromisoformat(args.start_date)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(build_calendar(start, args.days, args.title, args.timezone), encoding="utf-8")
    print(f"Wrote {args.days} study events to {args.output}")


if __name__ == "__main__":
    main()
