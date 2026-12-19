#!/usr/bin/env python3
"""Checks that the repo's guides still describe the repo.

    python3 scripts/check-docs.py

README.md, CONTRIBUTING.md and CLAUDE.md are written by hand, so they drift when the code moves.
Each check below compares a statement in them with the file that statement is about, and fails
with the line to fix. `check-links.py` covers links; this covers everything else that can be
checked without reading prose. Uses only the standard library.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDES = ["README.md", "CONTRIBUTING.md", "CLAUDE.md", "SECURITY.md"]
SKIP_DIRS = {".git", ".gradle", "build", "node_modules", "templates", "site", ".stryker-tmp"}
WALK_SKIP = {".git", ".gradle", "build", "node_modules", ".stryker-tmp", ".next", "out", ".generated", ".venv"}

# Paths the guides name that exist only after a build, or stand for a pattern.
GENERATED = ("out/", "site/out", "reports/", ".stryker-tmp", "site/.stryker-tmp")
PATH_LIKE = re.compile(r"^[\w.@-]+(/[\w.@-]+)*/?$")
FILE_SUFFIXES = (".md", ".py", ".sh", ".ts", ".tsx", ".mjs", ".kts", ".toml", ".yml", ".json", ".java")
PNPM_BUILT_IN = {"install", "exec", "add", "remove", "update", "run", "dlx", "audit", "why"}


def read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def lines_of(relative: str):
    return enumerate(read(relative).split("\n"), start=1)


def modules_in_settings() -> list[str]:
    block = re.search(r"include\((.*?)\)", read("settings.gradle.kts"), re.DOTALL)
    return re.findall(r'"([^"]+)"', block.group(1)) if block else []


def check_module_table(errors: list[str]) -> None:
    """Every Gradle module has a row in the README's layout table, and every row is a module."""
    rows = re.findall(r"^\| \[`([^`]+)`\]\(([^)]+)\) \| `learn\.", read("README.md"), re.MULTILINE)
    listed = [name for name, _ in rows]
    modules = modules_in_settings()
    for module in modules:
        if module not in listed:
            errors.append(f"README.md: module `{module}` is in settings.gradle.kts but has no row in the layout table")
    for name in listed:
        if name not in modules:
            errors.append(f"README.md: the layout table lists `{name}`, which settings.gradle.kts does not include")


def front_matter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    block = text[4 : text.find("\n---", 4)]
    return dict(re.findall(r"^(\w+):\s*(.*)$", block, re.MULTILINE))


def published_articles() -> dict[str, str]:
    """Path of every published article, relative to the root, with its series number."""
    found = {}
    for path in ROOT.rglob("README.md"):
        relative = path.relative_to(ROOT)
        if SKIP_DIRS.intersection(relative.parts):
            continue
        matter = front_matter(path)
        if matter.get("status") == "published":
            found[relative.as_posix()] = matter.get("series", "")
    return found


def check_published_table(errors: list[str]) -> None:
    """The README's "Published so far" table lists exactly the published articles, numbered by series."""
    section = read("README.md").split("## Published so far", 1)[-1].split("\n## ", 1)[0]
    rows = dict((link, number) for number, link in re.findall(r"^\| (\d+) \| \[[^\]]+\]\(([^)]+)\)", section, re.MULTILINE))
    published = published_articles()
    for article, series in published.items():
        if article not in rows:
            errors.append(f"README.md: published article {article} is missing from \"Published so far\"")
        elif rows[article] != series:
            errors.append(f"README.md: {article} is numbered {rows[article]} but its front matter says series {series}")
    for link in rows:
        if link not in published:
            errors.append(f"README.md: \"Published so far\" lists {link}, which is not a published article")


def check_catalogue_index(errors: list[str]) -> None:
    """Every catalogue file in topics/ is listed in topics/README.md."""
    index = read("topics/README.md")
    for path in sorted((ROOT / "topics").glob("*.md")):
        if path.name != "README.md" and f"]({path.name})" not in index:
            errors.append(f"topics/README.md: catalogue file {path.name} is not listed")


def site_scripts() -> dict[str, str]:
    return json.loads(read("site/package.json"))["scripts"]


def check_pnpm_commands(errors: list[str]) -> None:
    """Every `pnpm <script>` a guide tells the reader to run exists in site/package.json."""
    scripts = site_scripts()
    for guide in GUIDES:
        for number, line in lines_of(guide):
            # In backticks or at the start of a line in a code block, so prose such as
            # "the pnpm version" is not read as a command.
            for name in re.findall(r"(?:`|^\s*|&& )pnpm ([a-z][a-z:-]*)", line):
                if name not in scripts and name not in PNPM_BUILT_IN:
                    errors.append(f"{guide}:{number}: `pnpm {name}` is not a script in site/package.json")


def check_verify_steps(errors: list[str]) -> None:
    """CONTRIBUTING's table of what `pnpm verify` runs matches the script, in order."""
    actual = [step.strip() for step in site_scripts()["verify"].split("&&")]
    section = read("CONTRIBUTING.md").split("`pnpm verify` runs these", 1)[-1].split("\n\n", 2)[1]
    documented = re.findall(r"^\| [^|]+ \| `([^`]+)` \|", section, re.MULTILINE)
    if documented != actual:
        errors.append(
            "CONTRIBUTING.md: the `pnpm verify` table lists "
            f"{documented} but site/package.json runs {actual}"
        )
    claude = re.search(r"which runs (.*?) in that order", read("CLAUDE.md"), re.DOTALL)
    named = re.findall(r"`(pnpm [^`]+)`", claude.group(1)) if claude else []
    expected = [step for step in actual if not step.startswith("pnpm exec")]
    # CLAUDE.md gives the Playwright step in words, so `pnpm exec` steps are left out of both sides.
    if [step for step in named if step in expected] != expected:
        errors.append(f"CLAUDE.md: the steps of `pnpm verify` are given as {named} but site/package.json runs {actual}")


def names_in_repo() -> set[str]:
    """The name of every file and folder in the repo, for guides that name one without its path."""
    names: set[str] = set()
    for folder, folders, files in os.walk(ROOT):
        folders[:] = [name for name in folders if name not in WALK_SKIP]
        names.update(folders)
        names.update(files)
    return names


def exists(token: str, names: set[str]) -> bool:
    # A bare name such as `NOTES.md` or `animations/` means "the one in each topic folder".
    if "/" not in token.rstrip("/"):
        return token.rstrip("/") in names
    return any((base / token).exists() for base in (ROOT, ROOT / "site"))


def check_paths(errors: list[str]) -> None:
    """Every file or folder a guide names in backticks exists."""
    names = names_in_repo()
    for guide in GUIDES:
        in_fence = False
        for number, line in lines_of(guide):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for token in re.findall(r"`([^`\s]+)`", line):
                looks_like_path = "/" in token or token.endswith(FILE_SUFFIXES)
                if not looks_like_path or not PATH_LIKE.match(token) or token.startswith(GENERATED):
                    continue
                # A leading dot is a file extension; `.trace.json` inside a name is an example file.
                if "NNN" in token or token.startswith((".", "learn.", "org.", "java.")) or ".trace.json" in token:
                    continue
                if not exists(token, names):
                    errors.append(f"{guide}:{number}: `{token}` does not exist")
            # A command such as `python3 scripts/progress.py` has a space, so the loop above skips it.
            for script in re.findall(r"`python3 (scripts/[\w.-]+\.py)[^`]*`", line):
                if not (ROOT / script).exists():
                    errors.append(f"{guide}:{number}: `{script}` does not exist")


def workflows() -> str:
    return "".join(path.read_text(encoding="utf-8") for path in sorted((ROOT / ".github" / "workflows").glob("*.yml")))


def check_versions(errors: list[str]) -> None:
    """The Java, pnpm and coverage versions the guides give are the ones the build uses."""
    java = re.search(r'^java = "(\d+)"', read("gradle/libs.versions.toml"), re.MULTILINE)
    pnpm = re.match(r"pnpm@(\d+)\.", json.loads(read("site/package.json"))["packageManager"])
    coverage = re.search(r"\bcoverage==([\d.]+\d)", workflows())
    for guide in GUIDES:
        for number, line in lines_of(guide):
            for stated in re.findall(r"\b(?:Java|JDK) (\d{2})\b(?! up)", line):
                if java and stated != java.group(1) and "from 17" not in line:
                    errors.append(f"{guide}:{number}: says Java {stated}, but gradle/libs.versions.toml says {java.group(1)}")
            for stated in re.findall(r"\bpnpm (\d+)\b", line):
                if pnpm and stated != pnpm.group(1):
                    errors.append(f"{guide}:{number}: says pnpm {stated}, but site/package.json pins pnpm {pnpm.group(1)}")
            for stated in re.findall(r"\bcoverage==([\d.]+\d)", line):
                if coverage and stated != coverage.group(1):
                    errors.append(f"{guide}:{number}: says coverage=={stated}, but the workflow runs coverage=={coverage.group(1)}")


def check_workflow_jobs(errors: list[str]) -> None:
    """Every script the guides list as a gate is run by a workflow, so the guides and CI agree."""
    run = workflows()
    for script in ("scripts/check-links.py", "scripts/check-diagrams.py", "scripts/check-docs.py", "scripts/tests"):
        if script not in run:
            errors.append(f".github/workflows: no workflow runs {script}")
        if script not in read("CONTRIBUTING.md"):
            errors.append(f"CONTRIBUTING.md: does not mention {script}")


def check_weekend_plan(errors: list[str]) -> None:
    """The roadmap's item counts and weekend total match the weekend plan, which keeps one review in four."""
    stages: dict[int, list[str]] = {}
    stage = None
    for line in read("docs/weekend-plan.md").split("\n"):
        heading = re.match(r"## (?:Stage (\d+):)?", line)
        item = re.match(r"- \[[ x]\] P\d{3} (.*)", line)
        if heading:
            stage = heading.group(1)
        elif item and stage:
            stages.setdefault(int(stage), []).append(item.group(1))
    roadmap = read("docs/roadmap.md")
    stated = {int(number): count for number, count in re.findall(r"^\| (\d+) \| .* \| (\d+) \| ", roadmap, re.MULTILINE)}
    for number in sorted(set(stages) | set(stated)):
        listed = len(stages.get(number, []))
        if stated.get(number) != str(listed):
            errors.append(f"docs/roadmap.md: stage {number} is given {stated.get(number, 'no')} items, but docs/weekend-plan.md lists {listed}")
    items = [item for number in sorted(stages) for item in stages[number]]
    weekends = (len(items) + 1) // 2
    if not re.search(rf"\btake {weekends} weekends\b", roadmap):
        errors.append(f"docs/roadmap.md: should say the itemised stages take {weekends} weekends at two items each")
    builds = [position for position, item in enumerate(items) if item.startswith("Build:")]
    counted = items[builds[0] :] if builds else []
    reviews = sum(1 for item in counted if item.startswith("Review:"))
    if reviews * 4 < len(counted):
        errors.append(f"docs/weekend-plan.md: {reviews} of the {len(counted)} items from the first Build item on are Review items, fewer than one in four")


CHECKS = [
    check_module_table,
    check_published_table,
    check_catalogue_index,
    check_pnpm_commands,
    check_verify_steps,
    check_paths,
    check_versions,
    check_workflow_jobs,
    check_weekend_plan,
]


def main() -> int:
    errors: list[str] = []
    for check in CHECKS:
        check(errors)
    for error in errors:
        print(error)
    print(f"{len(CHECKS)} document checks run, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
