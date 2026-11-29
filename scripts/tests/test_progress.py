"""Tests for scripts/progress.py."""

from __future__ import annotations

import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

from support import captured, load, run_as_script, write

progress = load("progress.py")

TODAY = date(2026, 12, 28)


def queue(text: str):
    return list(progress.read_queue(text, "weekday-plan.md"))


class ReadQueueTest(unittest.TestCase):
    def test_each_item_carries_its_lane_stage_and_day(self):
        text = "\n".join(
            [
                "# Plan",
                "- [ ] W000 before any stage",
                "## Practice",
                "Some prose.",
                "- [x] W001 Two sum (done 2026-11-30)",
                "- [ ] W002 Three sum",
                "- [link](elsewhere.md) is a list entry but not an item",
                "## Learning: stage A",
                "- [x] L001 Dynamic array (done 2026-12-01)  ",
                "- [ ] P001 Build Lucene",
            ]
        )
        self.assertEqual(
            queue(text),
            [
                ("W", "", False, None),
                ("W", "Practice", True, date(2026, 11, 30)),
                ("W", "Practice", False, None),
                ("L", "Learning: stage A", True, date(2026, 12, 1)),
                ("P", "Learning: stage A", False, None),
            ],
        )

    def test_a_note_in_brackets_before_the_date_is_part_of_the_item(self):
        self.assertEqual(queue("- [x] W001 Redo (timed) (done 2026-11-30)"), [("W", "", True, date(2026, 11, 30))])

    def assert_rejected(self, text: str, message: str):
        with self.assertRaises(SystemExit) as raised:
            queue(text)
        self.assertEqual(raised.exception.code, message)

    def test_an_item_that_cannot_be_read_stops_the_report(self):
        self.assert_rejected(
            "intro\n- [X] W001 Two sum",
            "docs/weekday-plan.md:2: cannot read this item: - [X] W001 Two sum",
        )
        self.assert_rejected("- [ ] W01 Two sum", "docs/weekday-plan.md:1: cannot read this item: - [ ] W01 Two sum")

    def test_an_id_used_twice_is_rejected_with_both_lines(self):
        self.assert_rejected(
            "- [ ] W001 Two sum\n\n- [ ] W001 Three sum",
            "docs/weekday-plan.md:3: W001 is already used on line 1",
        )

    def test_a_tick_without_a_date_is_rejected(self):
        self.assert_rejected(
            "- [x] W001 Two sum",
            "docs/weekday-plan.md:1: ticked without a date; add (done YYYY-MM-DD) at the end of the line",
        )

    def test_a_date_without_a_tick_is_rejected(self):
        self.assert_rejected(
            "- [ ] W001 Two sum (done 2026-11-30)",
            "docs/weekday-plan.md:1: has a done date but is not ticked",
        )

    def test_a_date_that_does_not_exist_is_rejected(self):
        self.assert_rejected(
            "- [x] W001 Two sum (done 2026-02-30)",
            "docs/weekday-plan.md:1: 2026-02-30 is not a real date",
        )

    def test_the_plan_name_defaults_to_plan(self):
        with self.assertRaises(SystemExit) as raised:
            list(progress.read_queue("- [x] W001 Two sum"))
        self.assertTrue(raised.exception.code.startswith("docs/plan:1: "))


class PaceTest(unittest.TestCase):
    def test_no_ticks_gives_no_pace(self):
        self.assertIsNone(progress.pace([], TODAY))

    def test_the_window_is_the_28_days_ending_today(self):
        first_in_window = date(2026, 12, 1)
        last_outside = date(2026, 11, 30)
        self.assertEqual(progress.pace([last_outside, first_in_window, TODAY], TODAY), 2 / 4)
        self.assertEqual(progress.pace([last_outside], TODAY), 0)

    def test_a_later_start_shortens_the_window_to_the_days_since_the_first_item(self):
        days = [date(2026, 12, 15)] * 6
        self.assertEqual(progress.pace(days, TODAY), 6 / 2)

    def test_the_first_days_are_measured_against_a_full_week(self):
        self.assertEqual(progress.pace([TODAY, TODAY], TODAY), 2.0)
        self.assertEqual(progress.pace([date(2026, 12, 22)] * 3, TODAY), 3.0)
        self.assertEqual(progress.pace([date(2026, 12, 21)] * 8, TODAY), 7.0)


def plan(*sections: tuple[str, str, int, list[str]]) -> str:
    """Builds a plan from (heading, lane, size, done days): the first items of each stage are the ticked ones."""
    lines = []
    counts: dict[str, int] = {}
    for heading, lane, size, done in sections:
        lines.append(f"## {heading}")
        for index in range(size):
            counts[lane] = counts.get(lane, 0) + 1
            tick = f"- [x] {lane}{counts[lane]:03} item (done {done[index]})" if index < len(done) else f"- [ ] {lane}{counts[lane]:03} item"
            lines.append(tick)
    return "\n".join(lines)


class ReportTest(unittest.TestCase):
    def test_with_nothing_ticked_every_date_assumes_the_planned_pace(self):
        texts = {
            "weekday-plan.md": plan(("Practice 1", "W", 10, []), ("Practice 2", "W", 5, []), ("Stage A", "L", 10, []), ("Stage B", "L", 20, [])),
            "weekend-plan.md": plan(("Stage 0", "P", 4, []), ("Stage 1", "P", 2, [])),
        }
        self.assertEqual(
            progress.report(texts, date(2026, 11, 30)),
            [
                "Weekday practice: 0 of 15 items done.",
                "  Nothing ticked yet, so the dates below assume the planned 5 items a week.",
                # 20 items left in the two first stages at 5 + 5 a week is two weeks.
                "  Practice 1: 0 of 10, about 2026-12-14",
                "  Practice 2: 0 of 5, about 2026-12-21",
                "  The first stage shares its hours with the other weekday list, so the two are projected to end together.",
                "",
                "Weekday learning and blog: 0 of 30 items done.",
                "  Nothing ticked yet, so the dates below assume the planned 5 items a week.",
                "  Stage A: 0 of 10, about 2026-12-14",
                "  Stage B: 0 of 20, about 2027-01-11",
                "  The first stage shares its hours with the other weekday list, so the two are projected to end together.",
                "",
                "Weekends: 0 of 6 items done.",
                "  Nothing ticked yet, so the dates below assume the planned 2 items a week.",
                "  Stage 0: 0 of 4, about 2026-12-14",
                "  Stage 1: 0 of 2, about 2026-12-21",
                "",
            ],
        )

    def test_a_measured_pace_replaces_the_planned_one(self):
        # Four items in the four weeks ending today: one a week.
        days = ["2026-12-01", "2026-12-12", "2026-12-19", "2026-12-26"]
        texts = {"weekend-plan.md": plan(("Stage 0", "P", 4, days), ("Stage 1", "P", 3, []), ("Stage 2", "P", 2, []))}
        self.assertEqual(
            progress.report(texts, TODAY)[-6:],
            [
                "Weekends: 4 of 9 items done.",
                "  Pace: 1.0 items a week over the last four weeks (planned 2).",
                "  Stage 0: 4 of 4, finished",
                "  Stage 1: 0 of 3, about 2027-01-18",
                "  Stage 2: 0 of 2, about 2027-02-01",
                "",
            ],
        )

    def test_a_stale_list_falls_back_to_the_planned_pace(self):
        texts = {"weekend-plan.md": plan(("Stage 0", "P", 5, ["2026-10-03"]))}
        self.assertEqual(
            progress.report(texts, TODAY)[-4:],
            [
                "Weekends: 1 of 5 items done.",
                "  Nothing done in the last four weeks; the dates below assume the planned 2 items a week.",
                "  Stage 0: 1 of 5, about 2027-01-11",
                "",
            ],
        )

    def test_a_stage_is_finished_on_its_own_count_even_if_an_earlier_one_is_open(self):
        days = ["2026-12-01", "2026-12-12", "2026-12-19", "2026-12-26"]
        texts = {"weekend-plan.md": plan(("Stage 0", "P", 2, []), ("Stage 1", "P", 4, days))}
        self.assertEqual(
            progress.report(texts, TODAY)[-3:-1],
            ["  Stage 0: 0 of 2, about 2027-01-11", "  Stage 1: 4 of 4, finished"],
        )

    def test_the_weekday_lists_stop_sharing_once_one_first_stage_is_finished(self):
        done = ["2026-12-21", "2026-12-22"]
        texts = {
            "weekday-plan.md": plan(("Practice 1", "W", 2, done), ("Practice 2", "W", 4, []), ("Stage A", "L", 10, [])),
        }
        out = progress.report(texts, TODAY)
        self.assertNotIn("  The first stage shares its hours with the other weekday list, so the two are projected to end together.", out)
        self.assertEqual(
            out[:9],
            [
                "Weekday practice: 2 of 6 items done.",
                "  Pace: 1.8 items a week over the last four weeks (planned 5).",
                "  Practice 1: 2 of 2, finished",
                "  Practice 2: 0 of 4, about 2027-01-13",
                "",
                "Weekday learning and blog: 0 of 10 items done.",
                "  Nothing ticked yet, so the dates below assume the planned 5 items a week.",
                "  Stage A: 0 of 10, about 2027-01-11",
                "",
            ],
        )

    def test_the_shared_projection_adds_the_two_measured_paces(self):
        # Practice at 5 a week and learning at 2.5 a week, with 15 + 15 items left: four weeks.
        practice = ["2026-12-01"] * 20
        learning = ["2026-12-01"] * 10
        texts = {
            "weekday-plan.md": plan(("Practice 1", "W", 35, practice), ("Practice 2", "W", 10, []), ("Stage A", "L", 25, learning)),
        }
        out = progress.report(texts, TODAY)
        self.assertEqual(out[1], "  Pace: 5.0 items a week over the last four weeks (planned 5).")
        self.assertEqual(out[2], "  Practice 1: 20 of 35, about 2027-01-25")
        self.assertEqual(out[3], "  Practice 2: 0 of 10, about 2027-02-08")
        self.assertEqual(out[7], "  Pace: 2.5 items a week over the last four weeks (planned 5).")
        self.assertEqual(out[8], "  Stage A: 10 of 25, about 2027-01-25")

    def test_a_list_with_no_items_reports_nothing_done_and_shares_nothing(self):
        out = progress.report({"weekday-plan.md": plan(("Practice 1", "W", 5, []))}, date(2026, 11, 30))
        self.assertEqual(
            out,
            [
                "Weekday practice: 0 of 5 items done.",
                "  Nothing ticked yet, so the dates below assume the planned 5 items a week.",
                "  Practice 1: 0 of 5, about 2026-12-07",
                "",
                "Weekday learning and blog: 0 of 0 items done.",
                "  Nothing ticked yet, so the dates below assume the planned 5 items a week.",
                "",
                "Weekends: 0 of 0 items done.",
                "  Nothing ticked yet, so the dates below assume the planned 2 items a week.",
                "",
            ],
        )

    def test_an_error_names_the_plan_it_was_found_in(self):
        with self.assertRaises(SystemExit) as raised:
            progress.report({"weekend-plan.md": "- [x] P001 Build Lucene"}, TODAY)
        self.assertTrue(raised.exception.code.startswith("docs/weekend-plan.md:1: "))


class MainTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        docs = Path(folder.name)
        write(docs, "weekday-plan.md", plan(("Practice 1", "W", 5, []), ("Stage A", "L", 5, [])))
        write(docs, "weekend-plan.md", plan(("Stage 0", "P", 2, [])))
        patch = mock.patch.object(progress, "DOCS", docs)
        patch.start()
        self.addCleanup(patch.stop)

    def test_the_date_can_be_given_as_an_argument(self):
        code, lines = captured(progress.main, ["progress.py", "2026-11-30"])
        self.assertEqual(code, 0)
        self.assertEqual(lines[2], "  Practice 1: 0 of 5, about 2026-12-07")
        self.assertEqual(lines[-2], "  Stage 0: 0 of 2, about 2026-12-07")

    def test_without_an_argument_the_date_is_today(self):
        with mock.patch.object(progress, "date", wraps=date) as clock:
            clock.today.return_value = date(2027, 1, 4)
            _, lines = captured(progress.main, ["progress.py"])
        self.assertEqual(lines[2], "  Practice 1: 0 of 5, about 2027-01-11")

    def test_running_the_script_reports_on_the_plans_in_this_repo(self):
        code, lines = run_as_script("progress.py", "2026-11-30")
        self.assertEqual(code, 0)
        self.assertRegex(lines[0], r"^Weekday practice: \d+ of \d+ items done\.$")
        self.assertTrue(any(line.startswith("Weekends: ") for line in lines))


if __name__ == "__main__":
    unittest.main()
