"""Fails when a script in the folder above has no test file, so a new script cannot arrive untested."""

from __future__ import annotations

import configparser
import unittest

from support import REPO, SCRIPTS


class GatesTest(unittest.TestCase):
    def test_every_script_has_a_test_file(self):
        scripts = sorted(path for path in SCRIPTS.iterdir() if path.suffix in {".py", ".sh"})
        self.assertGreaterEqual(len(scripts), 4)
        for script in scripts:
            with self.subTest(script=script.name):
                expected = SCRIPTS / "tests" / f"test_{script.stem.replace('-', '_')}.py"
                self.assertTrue(expected.exists(), f"{script.name} needs {expected.relative_to(REPO)}")

    def test_everything_in_the_scripts_folder_is_a_script_or_its_tests(self):
        # A script in another language would slip past the check above, so new kinds of file are named here first.
        others = sorted(path.name for path in SCRIPTS.iterdir() if path.suffix not in {".py", ".sh"})
        self.assertEqual([name for name in others if name != "__pycache__"], ["tests"])

    def test_coverage_measures_every_python_script_with_branches_and_fails_below_100(self):
        config = configparser.ConfigParser()
        config.read(REPO / ".coveragerc")
        self.assertEqual(config["run"]["source"].split(), ["scripts"])
        self.assertEqual(config["run"]["branch"], "True")
        self.assertEqual(config["run"]["omit"].split(), ["scripts/tests/*"])
        self.assertEqual(config["report"]["fail_under"], "100")


if __name__ == "__main__":
    unittest.main()
