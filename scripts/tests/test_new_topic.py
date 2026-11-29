"""Tests for scripts/new-topic.sh.

The script finds the repo from its own location, so each test runs a copy of it inside a throwaway repo.
Coverage is not measured for shell, so the tests below are written to take every branch of the script by hand.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from support import REPO, SCRIPTS

SEGMENTS = {
    "data-structures": "ds",
    "algorithms": "algo",
    "machine-learning": "ml",
    "search": "search",
    "concurrency": "concurrency",
    "oo-design": "ood",
    "design-patterns": "patterns",
    "enterprise-integration-patterns": "eip",
    "distributed-systems": "distributed",
    "microservices-patterns": "microservices",
    "system-design": "sysdesign",
    "library-studies": "libstudy",
    "challenges": "challenges",
}
# Gradle modules that hold no topics.
NOT_FOR_TOPICS = {"benchmarks", "trace"}


class NewTopicTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        (self.root / "scripts").mkdir()
        shutil.copy(SCRIPTS / "new-topic.sh", self.root / "scripts")
        shutil.copytree(REPO / "templates", self.root / "templates")

    def run_script(self, *args: str, cwd: Path | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(
            ["bash", str(self.root / "scripts" / "new-topic.sh"), *args],
            capture_output=True,
            text=True,
            cwd=cwd or self.root,
            check=False,
        )

    def created(self) -> list[str]:
        return sorted(path.relative_to(self.root).as_posix() for path in self.root.rglob("*") if path.is_file() and "src" in path.parts)

    def assert_refused(self, result: subprocess.CompletedProcess, *messages: str):
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        for message in messages:
            self.assertIn(message, result.stderr)
        self.assertEqual(self.created(), [])

    def test_it_creates_the_article_the_notes_the_package_and_a_test(self):
        result = self.run_script("algorithms", "binary-search", "Binary search")
        self.assertEqual((result.returncode, result.stderr), (0, ""))
        main = "algorithms/src/main/java/learn/algo/binarysearch"
        test = "algorithms/src/test/java/learn/algo/binarysearch"
        self.assertEqual(
            self.created(),
            [f"{main}/NOTES.md", f"{main}/README.md", f"{main}/package-info.java", f"{test}/BinarySearchTest.java"],
        )
        self.assertEqual(
            (self.root / main / "package-info.java").read_text(),
            "/** Binary search. See README.md in this folder for the article. */\npackage learn.algo.binarysearch;\n",
        )
        test_class = (self.root / test / "BinarySearchTest.java").read_text()
        self.assertTrue(test_class.startswith("package learn.algo.binarysearch;\n"))
        self.assertIn("class BinarySearchTest {", test_class)
        self.assertIn('@Disabled("Replace with the first real test")', test_class)

        article = (self.root / main / "README.md").read_text()
        template = (REPO / "templates" / "ARTICLE.md").read_text()
        self.assertEqual(article, template.replace("{{TITLE}}", "Binary search"))
        self.assertIn("{{TITLE}}", template)
        notes = (self.root / main / "NOTES.md").read_text()
        self.assertEqual(notes, (REPO / "templates" / "NOTES.md").read_text().replace("{{TITLE}}", "Binary search"))

        self.assertEqual(
            result.stdout.splitlines(),
            [
                "Created:",
                f"  {main}/README.md   (article, status: draft)",
                f"  {main}/NOTES.md    (question log)",
                f"  {test}/BinarySearchTest.java",
                "",
                "Next: move any questions for this topic out of docs/question-inbox.md,",
                "then run ./gradlew :algorithms:test",
                "",
                "Animations: none yet. When a step is worth animating, record a trace into",
                f"  {main}/animations/",
                "with ./gradlew test -Ptraces.update, then run pnpm stills from site/.",
                'The folder appears with the first trace; CONTRIBUTING.md, "Adding an animation", has the steps.',
            ],
        )

    def test_every_module_gets_its_own_package_segment(self):
        for module, segment in SEGMENTS.items():
            with self.subTest(module=module):
                result = self.run_script(module, "lru-cache")
                self.assertEqual((result.returncode, result.stderr), (0, ""))
                package = self.root / module / "src/main/java/learn" / segment / "lrucache" / "package-info.java"
                self.assertIn(f"package learn.{segment}.lrucache;", package.read_text())
                self.assertTrue((self.root / module / "src/test/java/learn" / segment / "lrucache" / "LruCacheTest.java").exists())

    def test_the_modules_it_accepts_are_the_topic_modules_of_the_build(self):
        settings = (REPO / "settings.gradle.kts").read_text()
        included = re.findall(r'"([^"]+)"', re.search(r"include\((.*?)\)", settings, re.DOTALL).group(1))
        self.assertEqual(sorted(SEGMENTS), sorted(set(included) - NOT_FOR_TOPICS))
        usage = self.run_script().stderr
        listed = " ".join(line.split(":", 1)[-1] for line in usage.splitlines()[1:]).split()
        self.assertEqual(sorted(listed), sorted(SEGMENTS))

    def test_the_title_defaults_to_the_slug_as_a_sentence(self):
        self.run_script("data-structures", "open-addressing-hash-set")
        folder = self.root / "data-structures/src/main/java/learn/ds/openaddressinghashset"
        self.assertTrue((folder / "package-info.java").read_text().startswith("/** Open addressing hash set. See"))
        self.assertIn('title: "Open addressing hash set"', (folder / "README.md").read_text())
        self.assertTrue((self.root / "data-structures/src/test/java/learn/ds/openaddressinghashset/OpenAddressingHashSetTest.java").exists())

    def test_a_title_is_copied_as_it_is_whatever_characters_it_holds(self):
        title = r"Search & sort: A/B \ C|D, 100% {{TITLE}}"
        result = self.run_script("search", "odd-title", title)
        self.assertEqual((result.returncode, result.stderr), (0, ""))
        folder = self.root / "search/src/main/java/learn/search/oddtitle"
        template = (REPO / "templates" / "ARTICLE.md").read_text()
        self.assertEqual((folder / "README.md").read_text(), template.replace("{{TITLE}}", title))
        self.assertIn(f"# Notes: {title}", (folder / "NOTES.md").read_text())
        self.assertTrue((folder / "package-info.java").read_text().startswith(f"/** {title}. See"))

    def test_a_library_study_uses_its_own_article_template(self):
        self.run_script("library-studies", "java-hashmap", "java.util.HashMap")
        article = (self.root / "library-studies/src/main/java/learn/libstudy/javahashmap/README.md").read_text()
        template = (REPO / "templates" / "LIBRARY-STUDY.md").read_text()
        self.assertEqual(article, template.replace("{{TITLE}}", "java.util.HashMap"))
        self.assertNotEqual(template, (REPO / "templates" / "ARTICLE.md").read_text())

    def test_a_challenge_uses_its_own_template(self):
        self.run_script("challenges", "pair-sum-sorted", "Pair Sum - Sorted")
        article = (self.root / "challenges/src/main/java/learn/challenges/pairsumsorted/README.md").read_text()
        template = (REPO / "templates" / "CHALLENGE.md").read_text()
        self.assertEqual(article, template.replace("{{TITLE}}", "Pair Sum - Sorted"))
        self.assertIn("{{TITLE}}", template)
        self.assertNotEqual(template, (REPO / "templates" / "ARTICLE.md").read_text())

    def test_it_works_from_any_folder(self):
        with tempfile.TemporaryDirectory() as elsewhere:
            result = self.run_script("search", "bm25", cwd=Path(elsewhere))
            self.assertEqual(result.returncode, 0)
            self.assertEqual(list(Path(elsewhere).iterdir()), [])
        self.assertTrue((self.root / "search/src/main/java/learn/search/bm25/README.md").exists())

    def test_too_few_arguments_prints_the_usage(self):
        for args in ((), ("algorithms",)):
            with self.subTest(args=args):
                self.assert_refused(self.run_script(*args), 'usage: scripts/new-topic.sh <module> <slug> ["Title"]', "modules: data-structures")

    def test_an_unknown_module_is_refused_with_the_usage(self):
        self.assert_refused(self.run_script("trace", "binary-search"), "unknown module: trace", "usage: scripts/new-topic.sh")

    def test_a_slug_that_is_not_lower_case_words_joined_by_hyphens_is_refused(self):
        for slug in ("BinarySearch", "binary_search", "binary--search", "-binary", "binary-", "2sum", "binary search", ""):
            with self.subTest(slug=slug):
                self.assert_refused(
                    self.run_script("algorithms", slug),
                    "slug must be lower-case words joined by hyphens, e.g. binary-search",
                )

    def test_a_slug_may_hold_digits_after_its_first_letter(self):
        self.assertEqual(self.run_script("algorithms", "top-k-2-heaps").returncode, 0)
        self.assertTrue((self.root / "algorithms/src/test/java/learn/algo/topk2heaps/TopK2HeapsTest.java").exists())

    def test_a_topic_that_exists_is_not_overwritten(self):
        self.run_script("algorithms", "binary-search", "Binary search")
        article = self.root / "algorithms/src/main/java/learn/algo/binarysearch/README.md"
        article.write_text("my article")
        result = self.run_script("algorithms", "binary-search", "Another title")
        self.assertEqual(
            (result.returncode, result.stdout, result.stderr),
            (1, "", "already exists: algorithms/src/main/java/learn/algo/binarysearch\n"),
        )
        self.assertEqual(article.read_text(), "my article")


if __name__ == "__main__":
    unittest.main()
