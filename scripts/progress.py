#!/usr/bin/env python3
"""Reports progress through the weekday and weekend plans and where the current pace leads.

    python3 scripts/progress.py

The plans (docs/weekday-plan.md and docs/weekend-plan.md) have no dates. An item is ticked with the day it was done, and this script turns those
days into a pace (items a week over the last four weeks) and a projected finish for each stage.
Uses only the standard library.
"""

from __future__ import annotations

import re
import sys
from datetime import date, timedelta
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
PLANS = ("weekday-plan.md", "weekend-plan.md")
ITEM = re.compile(r"^- \[( |x)\] ([WLP])\d{3} .*?(?: \(done (\d{4}-\d{2}-\d{2})\))?$")
LANES = {
    "W": ("Weekday practice", 10.0),
    "L": ("Weekday learning and blog", 5.0),
    "P": ("Weekends", 2.0),
}
WINDOW = timedelta(weeks=4)


def read_queue(text: str, name: str = "plan"):
    """Yields (lane, stage, done, day) for each item, with the stage taken from the H2 above it."""
    stage = ""
    for number, line in enumerate(text.split("\n"), start=1):
        if line.startswith("## "):
            stage = line[3:]
        match = ITEM.match(line)
        if not match:
            if line.startswith("- [") and re.match(r"^- \[.\] [WLP]\d", line):
                raise SystemExit(f"docs/{name}:{number}: cannot read this item: {line}")
            continue
        ticked, lane, day = match.groups()
        if ticked == "x" and not day:
            raise SystemExit(f"docs/{name}:{number}: ticked without a date; add (done YYYY-MM-DD)")
        yield lane, stage, ticked == "x", date.fromisoformat(day) if day else None


def pace(days: list[date], today: date) -> float | None:
    """Items a week over the last four weeks, or since the first item if that is more recent."""
    if not days:
        return None
    start = max(min(days), today - WINDOW)
    weeks = max((today - start).days + 1, 7) / 7
    return sum(1 for day in days if day >= start) / weeks


def report(texts: dict[str, str], today: date) -> list[str]:
    items = [item for name, text in texts.items() for item in read_queue(text, name)]
    out = []
    for lane, (name, planned) in LANES.items():
        mine = [item for item in items if item[0] == lane]
        days = [day for _, _, done, day in mine if done]
        actual = pace(days, today)
        rate = actual or planned
        out.append(f"{name}: {len(days)} of {len(mine)} items done.")
        if actual is None:
            out.append(f"  Nothing ticked yet, so the dates below assume the planned {planned:g} items a week.")
        elif actual == 0:
            out.append(f"  Nothing done in the last four weeks; the dates below assume the planned {planned:g} items a week.")
            rate = planned
        else:
            out.append(f"  Pace: {actual:.1f} items a week over the last four weeks (planned {planned:g}).")
        left = 0
        stages = dict.fromkeys(stage for _, stage, _, _ in mine)
        for stage in stages:
            in_stage = [item for item in mine if item[1] == stage]
            remaining = sum(1 for item in in_stage if not item[2])
            left += remaining
            done = len(in_stage) - remaining
            when = "finished" if left == 0 else f"about {(today + timedelta(weeks=left / rate)).isoformat()}"
            out.append(f"  {stage}: {done} of {len(in_stage)}, {when}")
        out.append("")
    return out


if __name__ == "__main__":
    today = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
    texts = {name: (DOCS / name).read_text(encoding="utf-8") for name in PLANS}
    print("\n".join(report(texts, today)))
