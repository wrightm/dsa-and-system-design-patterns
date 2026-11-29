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
ITEM = re.compile(r"^- \[( |x)\] ([WLP]\d{3}) .*?(?: \(done (\d{4}-\d{2}-\d{2})\))?\s*$")
LANES = {
    "W": ("Weekday practice", 5.0),
    "L": ("Weekday learning and blog", 5.0),
    "P": ("Weekends", 2.0),
}
WINDOW = timedelta(weeks=4)
SHARED = ("W", "L")


def read_queue(text: str, name: str = "plan"):
    """Yields (lane, stage, done, day) for each item, with the stage taken from the H2 above it."""
    stage = ""
    seen: dict[str, int] = {}
    for number, line in enumerate(text.split("\n"), start=1):
        if line.startswith("## "):
            stage = line[3:]
        match = ITEM.match(line)
        if not match:
            if line.startswith("- [") and re.match(r"^- \[.\] [WLP]\d", line):
                raise SystemExit(f"docs/{name}:{number}: cannot read this item: {line}")
            continue
        ticked, ident, day = match.groups()
        lane = ident[0]
        if ident in seen:
            raise SystemExit(f"docs/{name}:{number}: {ident} is already used on line {seen[ident]}")
        seen[ident] = number
        if ticked == "x" and not day:
            raise SystemExit(f"docs/{name}:{number}: ticked without a date; add (done YYYY-MM-DD) at the end of the line")
        if ticked == " " and day:
            raise SystemExit(f"docs/{name}:{number}: has a done date but is not ticked")
        try:
            done_on = date.fromisoformat(day) if day else None
        except ValueError:
            raise SystemExit(f"docs/{name}:{number}: {day} is not a real date") from None
        yield lane, stage, ticked == "x", done_on


def pace(days: list[date], today: date) -> float | None:
    """Items a week over the last four weeks, or since the first item if that is more recent."""
    if not days:
        return None
    # The window is the 28 days ending today, both ends included.
    start = max(min(days), today - WINDOW + timedelta(days=1))
    weeks = max((today - start).days + 1, 7) / 7
    return sum(1 for day in days if day >= start) / weeks


def report(texts: dict[str, str], today: date) -> list[str]:
    items = [item for name, text in texts.items() for item in read_queue(text, name)]
    lanes = {}
    for lane, (name, planned) in LANES.items():
        mine = [item for item in items if item[0] == lane]
        days = [day for _, _, done, day in mine if done]
        actual = pace(days, today)
        stages = []
        for stage in dict.fromkeys(stage for _, stage, _, _ in mine):
            in_stage = [item for item in mine if item[1] == stage]
            stages.append((stage, len(in_stage), sum(1 for item in in_stage if not item[2])))
        lanes[lane] = (name, planned, mine, days, actual, actual or planned, stages)

    # The first stages of the two weekday lists share their hours: a learning topic waits for its
    # practice chapter, and a waiting hour goes on a second problem. So while both are open they
    # are projected to end together, at the two paces added up.
    shared = None
    first = [lanes[lane][6][0] for lane in SHARED if lanes[lane][6]]
    if len(first) == len(SHARED) and all(remaining for _, _, remaining in first):
        shared = sum(remaining for _, _, remaining in first) / sum(lanes[lane][5] for lane in SHARED)

    out = []
    for lane, (name, planned, mine, days, actual, rate, stages) in lanes.items():
        out.append(f"{name}: {len(days)} of {len(mine)} items done.")
        if actual is None:
            out.append(f"  Nothing ticked yet, so the dates below assume the planned {planned:g} items a week.")
        elif actual == 0:
            out.append(f"  Nothing done in the last four weeks; the dates below assume the planned {planned:g} items a week.")
        else:
            out.append(f"  Pace: {actual:.1f} items a week over the last four weeks (planned {planned:g}).")
        together = shared is not None and lane in SHARED
        weeks = 0.0
        for index, (stage, size, remaining) in enumerate(stages):
            weeks = shared if together and index == 0 else weeks + remaining / rate
            when = "finished" if remaining == 0 else f"about {(today + timedelta(weeks=weeks)).isoformat()}"
            out.append(f"  {stage}: {size - remaining} of {size}, {when}")
        if together:
            out.append("  The first stage shares its hours with the other weekday list, so the two are projected to end together.")
        out.append("")
    return out


def main(argv: list[str]) -> int:
    today = date.fromisoformat(argv[1]) if len(argv) > 1 else date.today()
    texts = {name: (DOCS / name).read_text(encoding="utf-8") for name in PLANS}
    print("\n".join(report(texts, today)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
