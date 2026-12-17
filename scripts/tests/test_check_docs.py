"""Tests for scripts/check-docs.py.

Each test starts from a small repo in which every check passes, breaks one thing and expects the one error.
"""

from __future__ import annotations

import json
import unittest

from support import TempRepoTest, captured, load, run_as_script

docs = load("check-docs.py")

README = """# Repo

Needs Java 25 and pnpm 10. Run `pnpm verify` from `site/`.

## Layout

| Module | Package |
|---|---|
| [`data-structures`](data-structures/README.md) | `learn.ds` |
| [`search`](search/README.md) | `learn.search` |

## Published so far

| # | Article |
|---|---|
| 1 | [Hash map](data-structures/src/main/java/learn/ds/hashmap/README.md) |

## Licence

| 9 | [Not an article](LICENSE.md) |
"""

CONTRIBUTING = """# Contributing

Run `python3 scripts/check-links.py`, `python3 scripts/check-diagrams.py` and `python3 scripts/check-docs.py`.
The tests in `scripts/tests/` run with `pipx run coverage==7.17.5 run -m unittest discover -s scripts/tests`.

`pnpm verify` runs these, in order:

| Step | Command |
|---|---|
| Collect | `pnpm collect` |
| Unit tests | `pnpm test:coverage` |
| Smoke tests | `pnpm exec playwright test` |

Then it stops.
"""

CLAUDE = """# Rules

From `site/`: `pnpm install`, then `pnpm verify`, which runs `pnpm collect` and
`pnpm test:coverage` in that order. The pnpm version is pinned.
"""

PACKAGE = {
    "packageManager": "pnpm@10.30.3",
    "scripts": {
        "collect": "tsx scripts/run/collect.ts",
        "test:coverage": "vitest run --coverage",
        "verify": "pnpm collect && pnpm test:coverage && pnpm exec playwright test",
    },
}

WORKFLOW = """steps:
  - run: python3 scripts/check-links.py
  - run: python3 scripts/check-diagrams.py
  - run: python3 scripts/check-docs.py
  - run: pipx run coverage==7.17.5 run -m unittest discover -s scripts/tests
"""

PLAN = """# Weekend plan

## How the list works

- **Marking an item done:** tick it, like `- [x] P001 ... (done 2026-12-05)`.
- [ ] P000 Not in a stage, so not counted.

## Stage 0: set-up

- [x] P001 Study: the write path. (done 2026-12-05)
- [ ] P002 Review: read only, before any build.

## Stage 1: first merges

- [ ] P003 Build: a small HNSW.
- [ ] P004 Contribute: a test.
- [ ] P005 Study: merging.
- [ ] P006 Review: one open pull request.

## Later stages, in outline

- [ ] P008 Not itemised yet.
"""

ROADMAP = """# Roadmap

| Stage | Focus | Items | Passed when |
|---|---|---|---|
| 0 | Set-up | 2 | He can draw it |
| 1 | First merges | 4 | Three merged |
| 2 | Vectors | later | Set later |

At two items a weekend with none missed, stages 0 to 1 take 3 weekends.
"""

ARTICLE = "---\ntitle: Hash map\nstatus: published\nseries: 1\n---\n\n# Hash map\n"


class CheckDocsTest(TempRepoTest):
    module = docs

    def setUp(self):
        super().setUp()
        self.write("settings.gradle.kts", 'rootProject.name = "repo"\n\ninclude(\n    "data-structures",\n    "search",\n)\n')
        self.write("README.md", README)
        self.write("CONTRIBUTING.md", CONTRIBUTING)
        self.write("CLAUDE.md", CLAUDE)
        self.write("SECURITY.md", "# Security\n")
        self.write("site/package.json", json.dumps(PACKAGE))
        self.write("gradle/libs.versions.toml", '[versions]\njava = "25"\njunit = "5.13.4"\n')
        self.write(".github/workflows/ci.yml", WORKFLOW)
        self.write("scripts/tests/test_check_docs.py")
        self.write("scripts/check-links.py")
        self.write("scripts/check-docs.py")
        self.write("scripts/check-diagrams.py")
        self.write("topics/README.md", "- [Search](search.md)\n")
        self.write("topics/search.md", "# Search\n")
        self.write("data-structures/README.md", "# Data structures\n")
        self.write("data-structures/src/main/java/learn/ds/hashmap/README.md", ARTICLE)
        self.write("docs/weekend-plan.md", PLAN)
        self.write("docs/roadmap.md", ROADMAP)
        self.write("search/README.md", "---\ntitle: Search\nstatus: draft\n---\n")

    def errors(self, check) -> list[str]:
        found: list[str] = []
        check(found)
        return found

    def edit(self, relative: str, old: str, new: str):
        text = docs.read(relative)
        self.assertIn(old, text)
        self.write(relative, text.replace(old, new))

    def append(self, relative: str, text: str) -> int:
        """Adds lines to the end of a file and returns the number of the first one added."""
        before = docs.read(relative)
        self.write(relative, before + text)
        return before.count("\n") + 1

    def test_every_check_passes_on_a_repo_that_matches_its_guides(self):
        for check in docs.CHECKS:
            with self.subTest(check=check.__name__):
                self.assertEqual(self.errors(check), [])
        self.assertEqual(captured(docs.main), (0, [f"{len(docs.CHECKS)} document checks run, 0 problems"]))

    def test_main_prints_each_problem_and_fails(self):
        self.edit("settings.gradle.kts", '"search",', '"search",\n    "concurrency",')
        self.assertEqual(
            captured(docs.main),
            (
                1,
                [
                    "README.md: module `concurrency` is in settings.gradle.kts but has no row in the layout table",
                    f"{len(docs.CHECKS)} document checks run, 1 problems",
                ],
            ),
        )

    def test_every_check_is_registered(self):
        defined = [name for name in vars(docs) if name.startswith("check_")]
        self.assertEqual(sorted(defined), sorted(check.__name__ for check in docs.CHECKS))

    # The module table

    def test_a_module_without_a_row_is_reported(self):
        self.edit("README.md", "| [`search`](search/README.md) | `learn.search` |\n", "")
        self.assertEqual(
            self.errors(docs.check_module_table),
            ["README.md: module `search` is in settings.gradle.kts but has no row in the layout table"],
        )

    def test_a_row_without_a_module_is_reported(self):
        self.edit("settings.gradle.kts", '    "search",\n', "")
        self.assertEqual(
            self.errors(docs.check_module_table),
            ["README.md: the layout table lists `search`, which settings.gradle.kts does not include"],
        )

    def test_settings_with_no_include_block_has_no_modules(self):
        self.write("settings.gradle.kts", 'rootProject.name = "repo"\n')
        self.assertEqual(docs.modules_in_settings(), [])

    # Published articles

    def test_front_matter_is_read_as_keys_and_values(self):
        article = self.root / "data-structures/src/main/java/learn/ds/hashmap/README.md"
        self.assertEqual(docs.front_matter(article), {"title": "Hash map", "status": "published", "series": "1"})
        self.assertEqual(docs.front_matter(self.root / "data-structures/README.md"), {})

    def test_published_articles_leave_out_drafts_and_skipped_folders(self):
        self.write("site/content/articles/README.md", ARTICLE)
        self.write("templates/README.md", ARTICLE)
        self.write("search/src/main/java/learn/search/bm25/README.md", "---\nstatus: published\n---\n")
        self.assertEqual(
            docs.published_articles(),
            {
                "data-structures/src/main/java/learn/ds/hashmap/README.md": "1",
                "search/src/main/java/learn/search/bm25/README.md": "",
            },
        )

    def test_a_published_article_missing_from_the_table_is_reported(self):
        self.write("search/src/main/java/learn/search/bm25/README.md", ARTICLE.replace("series: 1", "series: 2"))
        self.assertEqual(
            self.errors(docs.check_published_table),
            ['README.md: published article search/src/main/java/learn/search/bm25/README.md is missing from "Published so far"'],
        )

    def test_a_series_number_that_differs_from_the_front_matter_is_reported(self):
        self.edit("README.md", "| 1 | [Hash map]", "| 2 | [Hash map]")
        self.assertEqual(
            self.errors(docs.check_published_table),
            ["README.md: data-structures/src/main/java/learn/ds/hashmap/README.md is numbered 2 but its front matter says series 1"],
        )

    def test_a_row_for_an_article_that_is_not_published_is_reported(self):
        self.edit("data-structures/src/main/java/learn/ds/hashmap/README.md", "status: published", "status: draft")
        self.assertEqual(
            self.errors(docs.check_published_table),
            ['README.md: "Published so far" lists data-structures/src/main/java/learn/ds/hashmap/README.md, which is not a published article'],
        )

    # The catalogue index

    def test_a_catalogue_file_missing_from_the_index_is_reported(self):
        self.write("topics/algorithms.md")
        self.write("topics/notes.txt")
        self.assertEqual(
            self.errors(docs.check_catalogue_index),
            ["topics/README.md: catalogue file algorithms.md is not listed"],
        )

    # pnpm commands

    def test_a_pnpm_command_that_is_not_a_script_is_reported(self):
        first = self.append(
            "SECURITY.md",
            "Run `pnpm stills`.\n```\npnpm lint && pnpm test:coverage && pnpm fmt\n  pnpm exec playwright test\n```\nThe pnpm version and pnpm install are prose.\nBuilt in: `pnpm audit`, `pnpm why qs`.\n",
        )
        self.assertEqual(
            self.errors(docs.check_pnpm_commands),
            [
                f"SECURITY.md:{first}: `pnpm stills` is not a script in site/package.json",
                f"SECURITY.md:{first + 2}: `pnpm lint` is not a script in site/package.json",
                f"SECURITY.md:{first + 2}: `pnpm fmt` is not a script in site/package.json",
            ],
        )

    # The steps of pnpm verify

    def test_a_verify_table_that_differs_from_the_script_is_reported(self):
        self.edit("CONTRIBUTING.md", "| Unit tests | `pnpm test:coverage` |\n", "")
        self.assertEqual(
            self.errors(docs.check_verify_steps),
            [
                "CONTRIBUTING.md: the `pnpm verify` table lists ['pnpm collect', 'pnpm exec playwright test'] but site/package.json runs "
                "['pnpm collect', 'pnpm test:coverage', 'pnpm exec playwright test']"
            ],
        )

    def test_verify_steps_in_the_wrong_order_in_claude_md_are_reported(self):
        self.edit("CLAUDE.md", "`pnpm collect` and\n`pnpm test:coverage`", "`pnpm test:coverage` and\n`pnpm collect`")
        self.assertEqual(
            self.errors(docs.check_verify_steps),
            [
                "CLAUDE.md: the steps of `pnpm verify` are given as ['pnpm test:coverage', 'pnpm collect'] but site/package.json runs "
                "['pnpm collect', 'pnpm test:coverage', 'pnpm exec playwright test']"
            ],
        )

    def test_claude_md_may_name_other_commands_among_the_steps(self):
        self.edit("CLAUDE.md", "`pnpm collect` and", "`pnpm collect`, `pnpm exec playwright test`, `pnpm mutation` and")
        self.assertEqual(self.errors(docs.check_verify_steps), [])

    def test_claude_md_without_the_verify_sentence_is_reported(self):
        self.edit("CLAUDE.md", "in that order", "one after another")
        self.assertEqual(
            self.errors(docs.check_verify_steps),
            [
                "CLAUDE.md: the steps of `pnpm verify` are given as [] but site/package.json runs "
                "['pnpm collect', 'pnpm test:coverage', 'pnpm exec playwright test']"
            ],
        )

    # Paths named in the guides

    def test_a_path_that_does_not_exist_is_reported(self):
        first = self.append("SECURITY.md", "See `docs/missing.md` and `drafts/` and `NOTES.md` and `lib/gone.ts`.\n")
        self.assertEqual(
            self.errors(docs.check_paths),
            [
                f"SECURITY.md:{first}: `docs/missing.md` does not exist",
                f"SECURITY.md:{first}: `drafts/` does not exist",
                f"SECURITY.md:{first}: `NOTES.md` does not exist",
                f"SECURITY.md:{first}: `lib/gone.ts` does not exist",
            ],
        )

    def test_a_path_is_found_from_the_root_from_site_or_by_its_bare_name(self):
        self.write("docs/roadmap.md")
        self.write("site/lib/content/articles.ts")
        self.write("search/src/main/java/learn/search/bm25/NOTES.md")
        self.write("search/src/main/java/learn/search/bm25/animations/put.trace.json")
        self.append(
            "SECURITY.md",
            "See `docs/roadmap.md`, `docs/`, `lib/content/articles.ts`, `NOTES.md`, `animations/`, `package.json` and `.github/workflows/`.\n",
        )
        self.assertEqual(self.errors(docs.check_paths), [])

    def test_a_bare_name_is_not_found_inside_a_folder_the_walk_skips(self):
        self.write("site/node_modules/pkg/NOTES.md")
        self.write("build/NOTES.md")
        first = self.append("SECURITY.md", "Each topic has a `NOTES.md`.\n")
        self.assertEqual(self.errors(docs.check_paths), [f"SECURITY.md:{first}: `NOTES.md` does not exist"])

    def test_tokens_that_are_not_paths_in_the_repo_are_left_alone(self):
        self.append(
            "SECURITY.md",
            "\n".join(
                [
                    "Built into `out/` and `site/out`, with `reports/mutation/` and `.stryker-tmp`.",
                    "Posts are `blog/linkedin/NNN-slug.md`; traces end `.trace.json`, like `put.trace.json`.",
                    "Packages `learn.trace`, `org.example/Thing.java` and `java.util/HashMap.java`; `learn.ds/x`.",
                    "Not paths: `<module>/<slug>.md`, `a|b.md`, `status: published`, `HashMap`, `main`.",
                    "  ```sh",
                    "cat `docs/missing.md`",
                    "```",
                    "",
                ]
            ),
        )
        self.assertEqual(self.errors(docs.check_paths), [])

    def test_a_script_named_in_a_python_command_must_exist(self):
        first = self.append(
            "SECURITY.md",
            "Run `python3 scripts/gone.py`, `python3 scripts/check-docs.py --quiet` and `python3 scripts/also-gone.py 2026-11-30`.\n",
        )
        self.assertEqual(
            self.errors(docs.check_paths),
            [
                f"SECURITY.md:{first}: `scripts/gone.py` does not exist",
                f"SECURITY.md:{first}: `scripts/also-gone.py` does not exist",
            ],
        )

    # Versions

    def test_a_java_version_that_differs_from_the_build_is_reported(self):
        first = self.append("SECURITY.md", "Needs Java 21.\nOr JDK 17 at least.\nMoved from 17 to Java 21 and then Java 25.\nJava 21 upwards works.\n")
        self.assertEqual(
            self.errors(docs.check_versions),
            [
                f"SECURITY.md:{first}: says Java 21, but gradle/libs.versions.toml says 25",
                f"SECURITY.md:{first + 1}: says Java 17, but gradle/libs.versions.toml says 25",
            ],
        )

    def test_a_pnpm_version_that_differs_from_the_pin_is_reported(self):
        first = self.append("SECURITY.md", "Needs pnpm 9 or pnpm 10.\n")
        self.assertEqual(
            self.errors(docs.check_versions),
            [f"SECURITY.md:{first}: says pnpm 9, but site/package.json pins pnpm 10"],
        )

    def test_a_coverage_version_that_differs_from_the_workflow_is_reported(self):
        first = self.append("SECURITY.md", "Run `pipx run coverage==7.17.4 report`, or `pipx run coverage==7.17.5 report`.\n")
        self.assertEqual(
            self.errors(docs.check_versions),
            [f"SECURITY.md:{first}: says coverage==7.17.4, but the workflow runs coverage==7.17.5"],
        )

    def test_versions_are_not_checked_when_the_build_does_not_state_them(self):
        self.write("gradle/libs.versions.toml", '[versions]\njunit = "5.13.4"\n')
        self.write("site/package.json", json.dumps({**PACKAGE, "packageManager": "yarn@4.0.0"}))
        self.write(".github/workflows/ci.yml", "steps: []\n")
        self.append("SECURITY.md", "Needs Java 21 and pnpm 9, and coverage==7.0.0.\n")
        self.assertEqual(self.errors(docs.check_versions), [])

    # Gates the guides list

    def test_a_gate_no_workflow_runs_is_reported(self):
        self.write(".github/workflows/ci.yml", "run: python3 scripts/check-links.py\n")
        self.write(".github/workflows/notes.txt", "python3 scripts/check-docs.py\n")
        self.assertEqual(
            self.errors(docs.check_workflow_jobs),
            [
                ".github/workflows: no workflow runs scripts/check-diagrams.py",
                ".github/workflows: no workflow runs scripts/check-docs.py",
                ".github/workflows: no workflow runs scripts/tests",
            ],
        )

    def test_a_gate_in_any_workflow_file_counts(self):
        self.write(".github/workflows/ci.yml", "run: python3 scripts/check-links.py\n")
        self.write(".github/workflows/docs.yml", "run: python3 scripts/check-docs.py\nrun: unittest discover -s scripts/tests\n")
        self.write(".github/workflows/diagrams.yml", "run: python3 scripts/check-diagrams.py\n")
        self.assertEqual(self.errors(docs.check_workflow_jobs), [])

    def test_a_gate_contributing_does_not_mention_is_reported(self):
        self.edit("CONTRIBUTING.md", "`python3 scripts/check-links.py`, ", "")
        self.assertEqual(
            self.errors(docs.check_workflow_jobs),
            ["CONTRIBUTING.md: does not mention scripts/check-links.py"],
        )

    # The weekend plan

    def test_a_stage_count_that_differs_from_the_plan_is_reported(self):
        self.edit("docs/roadmap.md", "| First merges | 4 |", "| First merges | 6 |")
        self.assertEqual(
            self.errors(docs.check_weekend_plan),
            ["docs/roadmap.md: stage 1 is given 6 items, but docs/weekend-plan.md lists 4"],
        )

    def test_a_ticked_item_is_counted(self):
        self.edit("docs/weekend-plan.md", "- [x] P001 Study: the write path. (done 2026-12-05)\n", "")
        self.assertEqual(
            self.errors(docs.check_weekend_plan),
            ["docs/roadmap.md: stage 0 is given 2 items, but docs/weekend-plan.md lists 1"],
        )

    def test_a_stage_the_roadmap_does_not_count_is_reported(self):
        self.edit("docs/roadmap.md", "| Vectors | later |", "| Vectors | 3 |")
        self.edit("docs/roadmap.md", "| First merges | 4 |", "| First merges | later |")
        self.assertEqual(
            self.errors(docs.check_weekend_plan),
            [
                "docs/roadmap.md: stage 1 is given no items, but docs/weekend-plan.md lists 4",
                "docs/roadmap.md: stage 2 is given 3 items, but docs/weekend-plan.md lists 0",
            ],
        )

    def test_stages_are_reported_in_number_order_past_nine(self):
        self.append("docs/weekend-plan.md", "\n## Stage 10: last\n\n- [ ] P009 Review: one more.\n")
        self.assertEqual(
            self.errors(docs.check_weekend_plan)[0],
            "docs/roadmap.md: stage 10 is given no items, but docs/weekend-plan.md lists 1",
        )

    def test_a_weekend_total_that_differs_from_the_plan_is_reported(self):
        self.edit("docs/roadmap.md", "take 3 weekends", "take 13 weekends")
        self.assertEqual(
            self.errors(docs.check_weekend_plan),
            ["docs/roadmap.md: should say the itemised stages take 3 weekends at two items each"],
        )

    def test_a_roadmap_without_the_weekend_total_is_reported(self):
        self.edit("docs/roadmap.md", "take 3 weekends", "take a while")
        self.assertEqual(
            self.errors(docs.check_weekend_plan),
            ["docs/roadmap.md: should say the itemised stages take 3 weekends at two items each"],
        )

    def test_fewer_than_one_review_in_four_from_the_first_build_on_is_reported(self):
        self.edit("docs/weekend-plan.md", "- [ ] P004 Contribute: a test.\n", "- [ ] P004 Contribute: a test.\n- [ ] P104 Contribute: another.\n")
        self.edit("docs/roadmap.md", "| First merges | 4 |", "| First merges | 5 |")
        self.edit("docs/roadmap.md", "take 3 weekends", "take 4 weekends")
        self.assertEqual(
            self.errors(docs.check_weekend_plan),
            ["docs/weekend-plan.md: 1 of the 5 items from the first Build item on are Review items, fewer than one in four"],
        )

    def test_a_review_before_the_first_build_does_not_count_towards_the_ratio(self):
        self.edit("docs/weekend-plan.md", "- [ ] P006 Review: one open pull request.\n", "- [ ] P006 Study: more.\n")
        self.assertEqual(
            self.errors(docs.check_weekend_plan),
            ["docs/weekend-plan.md: 0 of the 4 items from the first Build item on are Review items, fewer than one in four"],
        )

    def test_a_plan_with_no_build_item_has_no_ratio_to_keep(self):
        self.edit("docs/weekend-plan.md", "Build: a small HNSW.", "Study: HNSW.")
        self.edit("docs/weekend-plan.md", "- [ ] P006 Review: one open pull request.\n", "- [ ] P006 Study: more.\n")
        self.assertEqual(self.errors(docs.check_weekend_plan), [])


class CheckDocsScriptTest(unittest.TestCase):
    def test_running_the_script_checks_this_repo_and_exits_with_the_result(self):
        code, lines = run_as_script("check-docs.py")
        self.assertRegex(lines[-1], r"^\d+ document checks run, \d+ problems$")
        self.assertEqual(code, 0 if lines[-1].endswith(", 0 problems") else 1)


if __name__ == "__main__":
    unittest.main()
