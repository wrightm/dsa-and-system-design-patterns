"""Shared helpers for the tests of the scripts in the folder above."""

from __future__ import annotations

import importlib.util
import io
import runpy
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parent.parent
REPO = SCRIPTS.parent


def load(filename: str):
    """Imports a script by file name; `check-docs.py` cannot be imported by name because of its hyphen."""
    spec = importlib.util.spec_from_file_location(filename.removesuffix(".py").replace("-", "_"), SCRIPTS / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def write(root: Path, relative: str, text: str = "") -> Path:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def captured(function, *args) -> tuple[object, list[str]]:
    """Calls the function and returns its result with the lines it printed."""
    out = io.StringIO()
    with redirect_stdout(out):
        result = function(*args)
    return result, out.getvalue().splitlines()


def run_as_script(filename: str, *args: str) -> tuple[object, list[str]]:
    """Runs a script as `python3 scripts/<filename> <args>` would, against this repo."""

    def run():
        try:
            runpy.run_path(str(SCRIPTS / filename), run_name="__main__")
        except SystemExit as exit_:
            return exit_.code
        return None

    with mock.patch.object(sys, "argv", [filename, *args]):
        return captured(run)


class TempRepoTest(unittest.TestCase):
    """A test whose script reads a throwaway repo in place of this one."""

    module = None

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        patch = mock.patch.object(self.module, "ROOT", self.root)
        patch.start()
        self.addCleanup(patch.stop)

    def write(self, relative: str, text: str = "") -> Path:
        return write(self.root, relative, text)
