"""Tests for scripts/check-links.py."""

from __future__ import annotations

import unittest

from support import TempRepoTest, captured, load, run_as_script

links = load("check-links.py")


class CheckLinksTest(TempRepoTest):
    module = links

    def check(self) -> tuple[int, list[str]]:
        return captured(links.main)

    def test_a_link_to_a_file_that_exists_passes(self):
        self.write("a.md", "See [b](b.md) and [the folder](docs/).\n")
        self.write("b.md")
        self.write("docs/c.md")
        self.assertEqual(self.check(), (0, ["2 relative links checked, 0 broken"]))

    def test_a_link_to_a_missing_file_is_reported_with_its_line(self):
        self.write("docs/a.md", "# A\n\nSee [b](../nope.md).\n")
        self.assertEqual(
            self.check(),
            (1, ["docs/a.md:3: missing target ../nope.md", "1 relative links checked, 1 broken"]),
        )

    def test_a_missing_image_is_reported(self):
        self.write("a.md", "![diagram](img/missing.svg)\n")
        self.assertEqual(self.check()[1][0], "a.md:1: missing target img/missing.svg")

    def test_external_links_are_not_checked(self):
        self.write("a.md", "[a](https://example.org) [b](mailto:someone@example.org) [c](//cdn.example.org/x) [d](HTTP://EXAMPLE.ORG)\n")
        self.assertEqual(self.check(), (0, ["0 relative links checked, 0 broken"]))

    def test_an_anchor_must_be_a_heading_of_the_target(self):
        self.write("a.md", "[ok](b.md#second-part)\n[bad](b.md#third-part)\n")
        self.write("b.md", "# B\n\n## Second part\n")
        self.assertEqual(
            self.check(),
            (1, ["a.md:2: no heading for #third-part in b.md", "2 relative links checked, 1 broken"]),
        )

    def test_an_anchor_with_no_file_points_into_the_same_file(self):
        self.write("a.md", "# A\n\n## Here\n\n[ok](#here) [bad](#there)\n")
        self.assertEqual(
            self.check(),
            (1, ["a.md:5: no heading for #there in a.md", "2 relative links checked, 1 broken"]),
        )

    def test_an_anchor_on_a_file_that_is_not_markdown_is_not_checked(self):
        self.write("a.md", "[line](Code.java#L3)\n")
        self.write("Code.java")
        self.assertEqual(self.check(), (0, ["1 relative links checked, 0 broken"]))

    def test_links_inside_code_are_ignored(self):
        self.write(
            "a.md",
            "Inline `[x](gone.md)` is code.\n\n```\n[y](gone.md)\n```\n\n~~~\n[z](gone.md)\n~~~\n\n[real](gone.md)\n",
        )
        self.assertEqual(
            self.check(),
            (1, ["a.md:11: missing target gone.md", "1 relative links checked, 1 broken"]),
        )

    def test_files_are_checked_in_path_order(self):
        self.write("b.md", "[x](gone.md)\n")
        self.write("a.md", "[x](gone.md)\n")
        self.assertEqual(self.check()[1][:2], ["a.md:1: missing target gone.md", "b.md:1: missing target gone.md"])

    def test_generated_and_vendored_folders_are_skipped(self):
        broken = "[x](gone.md)\n"
        for skipped in (
            ".git/a.md",
            ".gradle/a.md",
            "build/a.md",
            "module/build/a.md",
            "site/.generated/a.md",
            "site/.venv/a.md",
            "site/node_modules/pkg/README.md",
            "templates/ARTICLE.md",
            "site/.stryker-tmp/sandbox/a.md",
            "site/content-src/index.md",
            "site/content/articles/a.md",
            "site/test/fixtures/a.md",
        ):
            self.write(skipped, broken)
        self.assertEqual(self.check(), (0, ["0 relative links checked, 0 broken"]))
        self.write("site/README.md", broken)
        self.write("content/a.md", broken)
        self.assertEqual(
            self.check()[1],
            ["content/a.md:1: missing target gone.md", "site/README.md:1: missing target gone.md", "2 relative links checked, 2 broken"],
        )

    def test_anchors_are_formed_the_way_github_forms_them(self):
        path = self.write(
            "a.md",
            "\n".join(
                [
                    "# The `put` method",
                    "## What's new? (and *why*)",
                    "### [Linked](other.md) title",
                    "## Closed heading ##",
                    "## snake_case-and-hyphen",
                    "Not a heading",
                    "####### Seven hashes is not a heading",
                    "```",
                    "# A comment in code",
                    "```",
                ]
            ),
        )
        self.assertEqual(
            links.anchors(path),
            {"the-put-method", "whats-new-and-why", "linked-title", "closed-heading", "snakecase-and-hyphen"},
        )

    def test_unfenced_lines_keep_their_line_numbers(self):
        path = self.write("a.md", "one\n  ```java\ncode\n  ```\nfive")
        self.assertEqual(list(links.unfenced_lines(path)), [(1, "one"), (5, "five")])


class CheckLinksScriptTest(unittest.TestCase):
    def test_running_the_script_checks_this_repo_and_exits_with_the_result(self):
        code, lines = run_as_script("check-links.py")
        self.assertRegex(lines[-1], r"^\d+ relative links checked, \d+ broken$")
        self.assertEqual(code, 0 if lines[-1].endswith(", 0 broken") else 1)


if __name__ == "__main__":
    unittest.main()
