#!/usr/bin/env python3
"""Checks that every architecture diagram in the repo's Markdown follows the house rules.

    python3 scripts/check-diagrams.py

A Mermaid block is an architecture diagram when it has a title in its front matter, or when it
is a sequence, state or class diagram. A flowchart with no title (the steps of an algorithm,
say) is left alone. The rules and a template for each type are in
.claude/skills/architecture-diagrams/SKILL.md. This script checks the ones a script can see:
the title, the type, the kind and shape of each box, a label on every arrow, the number of
boxes, and the key and then the text version that follow the diagram. It cannot tell whether a diagram
mixes levels or whether its labels are true.

Uses only the standard library.
"""

from __future__ import annotations

import re
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# The same folders check-links.py skips: generated, vendored or left over.
SKIP_DIRS = {".git", ".gradle", "build", ".generated", ".venv", "node_modules", "templates", ".stryker-tmp"}
MAX_BOXES = 9
# The level a title starts with, and the type of Mermaid diagram that draws it.
LEVELS = {
    "Context": "flowchart",
    "Containers": "flowchart",
    "Components": "flowchart",
    "Code": "classDiagram",
    "Sequence": "sequenceDiagram",
    "States": "stateDiagram-v2",
}
# Left alone when they carry no title: the steps of an algorithm, and charts of data. Every other type is checked.
LEFT_ALONE = ("", "flowchart", "graph", "pie", "gantt", "timeline", "mindmap", "journey", "gitGraph", "quadrantChart", "xychart", "xychart-beta", "sankey-beta", "radar-beta", "treemap-beta", "packet-beta")
# The kind of each box in a flowchart, and the bracket that opens its shape.
CLOSERS = {"([": "])", "[(": ")]", "{{": "}}", "[": "]"}
SHAPES = {"person": "([", "internal": "[", "external": "[", "store": "[(", "queue": "{{"}
DRAWN = {"person": '(["..."])', "internal": '["..."]', "external": '["..."]', "store": '[("...")]', "queue": '{{"..."}}'}
# Internal and external boxes share a shape, so the border has to tell them apart.
DASHED = "classDef external stroke-dasharray: 5 5"
HOUSE = "is not in the house style; see .claude/skills/architecture-diagrams/SKILL.md"

# A fence of backticks or tildes, then the text after it up to the next fence, heading or rule.
BLOCK = re.compile(
    r"^[ \t]*((`|~)\2{2,})mermaid(?:[ \t][^\n]*)?\n(.*?)^[ \t]*\1\2*[ \t]*$"
    r"(.*?)(?=^[ \t]*(?:```|~~~)|^[ \t]*#|^[ \t]*(?:-{3,}|\*{3,}|_{3,}|={3,})[ \t]*$|\Z)",
    re.MULTILINE | re.DOTALL,
)
# Any line that opens a Mermaid block, including the ways BLOCK cannot read.
# The line that opens or closes any fenced block, with whatever follows the fence on that line.
FENCE_LINE = re.compile(r"^[ \t>]*(`{3,}|~{3,})(.*)$")
FENCE = re.compile(r"^[ \t>]*(?:`{3,}|~{3,})[ \t]*mermaid\b", re.MULTILINE | re.IGNORECASE)
FRONT_MATTER = re.compile(r"\A\s*---[ \t]*\n(.*?)^[ \t]*---[ \t]*(?:\n|\Z)", re.MULTILINE | re.DOTALL)
TITLE = re.compile(r"^title:[ \t]*(.*?)[ \t]*$", re.MULTILINE)

NODE = re.compile(r'^(\w+)(\(\[|\[\(|\{\{|\[)"([^"]+)"(\]\)|\)\]|\}\}|\])(?::::(\w+))?$')
EDGE = re.compile(r"^(\w+)\s*(?:-->|-\.->|==>)\s*(?:\|([^|]*)\|)?\s*(\w+)$")
FRAME = re.compile(r"^subgraph\s+(\w+)")
DIRECTION = r"direction\s+(?:LR|RL|TB|TD|BT)$"
FLOW_OTHER = re.compile(rf'^(subgraph\s+\w+(?:\["[^"]*"\])?$|{DIRECTION}|{DASHED}$|end$)')

# The line that names the type, with nothing after it but a flowchart's direction.
HEADER = re.compile(r"^(?:flowchart(?:\s+(?:LR|RL|TB|TD|BT))?|sequenceDiagram|stateDiagram-v2|classDiagram)$")

# Mermaid ends a statement at a semicolon, so no label or alias may hold one: a second statement would hide behind it.
PARTICIPANT = re.compile(r"^(?:participant|actor)\s+(\w+)(?:\s+as\s+[^;]+)?$")
MESSAGE = re.compile(r"^(\w+)\s*-{1,2}(?:>>|>|x|\))\s*[+-]?(\w+)\s*(?::([^;]*))?$")
NOTE = re.compile(r"^Note\s+(?:over|left of|right of)\s+(\w+)(?:\s*,\s*(\w+))?\s*:[^;]*$")
ACTIVATION = re.compile(r"^(?:de)?activate\s+(\w+)$")
SEQUENCE_OTHER = re.compile(r"^((loop|alt|else|opt|par|and|rect|break|critical|option)\b[^;]*$|autonumber$|end$)")

STATE = re.compile(r'^state\s+(?:".+"\s+as\s+(\w+)|(\w+)\s*\{)$')
TRANSITION = re.compile(r"^(\[\*\]|\w+)\s*-->\s*(\[\*\]|\w+)\s*(?::([^;]*))?$")
STATE_OTHER = re.compile(rf"^({DIRECTION}|note\b[^;]*$|\}}$)")

RELATION = re.compile(
    r'^(\w+)\s*(?:"[^"]*"\s*)?(?:<\||\*|<|o(?=[-.]))?(?:--|\.\.)(?:\|>|\*|>|o(?=\s))?\s*(?:"[^"]*"\s*)?(\w+)\s*(?::([^;]*))?$'
)
CLASS = re.compile(r"^class\s+(\w+)\s*(\{)?$")
CLASS_OTHER = re.compile(rf"^({DIRECTION}|note\b[^;]*$)")

Problems = list[tuple[int, str]]
Lines = list[tuple[int, str]]


def markdown_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if not SKIP_DIRS.intersection(path.relative_to(ROOT).parts)
        # As in check-links.py: these are generated from the articles checked here, or are the site's own.
        and not any(path.is_relative_to(ROOT / "site" / d) for d in ("content-src", "content", "test"))
    )


def outside_code(text: str) -> str:
    """The text with the inside of every fenced block that is not Mermaid blanked, so an example of a diagram is not read as one."""
    kept, fence, mermaid = [], None, False
    for line in text.split("\n"):
        found = FENCE_LINE.match(line)
        if fence is None:
            if found:
                fence, mermaid = found.group(1), found.group(2).strip().lower().startswith("mermaid")
            kept.append(line)
        elif found and found.group(1).startswith(fence) and not found.group(2).strip():
            fence = None
            kept.append(line)
        else:
            kept.append(line if mermaid else "")
    return "\n".join(kept)


def undeclared(used: Lines, declared: set[str], how: str) -> Problems:
    return [(number, f"{name} is used but never declared {how}") for number, name in used if name not in declared]


def flowchart(lines: Lines) -> tuple[Problems, int]:
    problems, boxes, frames, used = [], set(), set(), []
    for number, text in lines:
        node, edge = NODE.match(text), EDGE.match(text)
        frames.update(FRAME.findall(text))
        if node:
            name, shape, label, closer, kind = node.groups()
            boxes.add(name)
            if CLOSERS[shape] != closer:
                problems.append((number, f"box {name} opens with `{shape}`, so it closes with `{CLOSERS[shape]}`"))
            if kind not in SHAPES:
                problems.append((number, f"box {name} needs a kind: :::person, :::internal, :::external, :::store or :::queue"))
            elif SHAPES[kind] != shape:
                problems.append((number, f"box {name} is a {kind}, which is drawn as {name}{DRAWN[kind]}:::{kind}"))
            first, *rest = re.split(r"<br\s*/?>", label, flags=re.IGNORECASE)
            if not (first.strip() and rest and rest[0].strip()):
                problems.append((number, f"box {name} needs a second line after `<br/>` saying what it does or what it runs on"))
        elif edge:
            source, label, target = edge.groups()
            used += [(number, source), (number, target)]
            if not (label or "").strip():
                problems.append(
                    (number, f"the arrow from {source} to {target} needs a label: a verb and what travels, as in `a -->|sends the query| b`")
                )
        elif not FLOW_OTHER.match(text):
            problems.append((number, f"`{text}` {HOUSE}"))
    framed = [(number, f"{name} is the frame round other boxes; draw the arrow to a box inside it") for number, name in used if name in frames]
    # A frame is drawn as a box round others, so it counts towards the limit too.
    return problems + framed + undeclared(used, boxes | frames, "as a box"), len(boxes | frames)


def sequence(lines: Lines) -> tuple[Problems, int]:
    problems, participants, used = [], set(), []
    for number, text in lines:
        participant, message = PARTICIPANT.match(text), MESSAGE.match(text)
        named = NOTE.match(text) or ACTIVATION.match(text)
        if participant:
            participants.add(participant.group(1))
        elif message:
            source, target, label = message.groups()
            used += [(number, source), (number, target)]
            if not (label or "").strip():
                problems.append((number, f"the message from {source} to {target} needs a label after a colon"))
        elif named:
            used += [(number, name) for name in named.groups() if name]
        elif not SEQUENCE_OTHER.match(text):
            problems.append((number, f"`{text}` {HOUSE}"))
    return problems + undeclared(used, participants, "with `participant` or `actor`"), len(participants)


def states(lines: Lines) -> tuple[Problems, int]:
    problems, found = [], set()
    for number, text in lines:
        state, transition = STATE.match(text), TRANSITION.match(text)
        if state:
            found.add(state.group(1) or state.group(2))
        elif transition:
            source, target, label = transition.groups()
            found.update({source, target} - {"[*]"})
            if "[*]" not in (source, target) and not (label or "").strip():
                problems.append((number, f"the transition from {source} to {target} needs a label after a colon saying what causes it"))
        elif not STATE_OTHER.match(text):
            problems.append((number, f"`{text}` {HOUSE}"))
    return problems, len(found)


def classes(lines: Lines) -> tuple[Problems, int]:
    """The members between the braces of a class are left alone; every other line is read."""
    problems, found, inside = [], set(), None
    for number, text in lines:
        if inside:
            inside = None if text == "}" else inside
            continue
        relation, declared = RELATION.match(text), CLASS.match(text)
        if relation:
            source, target, label = relation.groups()
            found.update({source, target})
            if not (label or "").strip():
                problems.append((number, f"the relation from {source} to {target} needs a label after a colon"))
        elif declared:
            found.add(declared.group(1))
            inside = (number, declared.group(1)) if declared.group(2) else None
        elif not CLASS_OTHER.match(text):
            problems.append((number, f"`{text}` {HOUSE}"))
    if inside:
        problems.append((inside[0], f"class {inside[1]} opens with `{{` and is never closed with `}}`"))
    return problems, len(found)


GRAMMARS = {"flowchart": flowchart, "sequenceDiagram": sequence, "stateDiagram-v2": states, "classDiagram": classes}


def check(body: str, fence: int, following: str) -> Problems | None:
    """The problems of one Mermaid block, or None when it is not an architecture diagram."""
    problems, title, bare = [], None, False
    front = FRONT_MATTER.match(body)
    if front:
        # Dedented, so a block indented under a list item still has its title at the top level.
        stated = TITLE.search(textwrap.dedent(front.group(1)))
        if stated:
            title = stated.group(1)
            bare = not (len(title) > 1 and title[0] == title[-1] == '"')
            title = title if bare else title[1:-1]
        body = "\n" * body.count("\n", 0, front.end()) + body[front.end() :]
    lines = [(fence + offset, text.strip()) for offset, text in enumerate(body.split("\n"), start=1)]
    lines = [(number, text) for number, text in lines if text and not text.startswith("%%")]
    kind = lines[0][1].split()[0] if lines else ""
    if kind == "---":
        return [(fence, "the front matter opened with `---` is never closed with a second `---`")]
    if title is None and kind in LEFT_ALONE:
        return None

    level, _, scope = (title or "").partition(":")
    if title is None:
        problems.append((fence, 'needs a title in its front matter, such as `title: "Sequence: one search request"`'))
    elif bare:
        problems.append((fence, "put the title in double quotes; Mermaid cannot read a bare title with a colon in it"))
    elif level not in LEVELS or not scope.strip():
        problems.append(
            (fence, f"the title must be a level and a scope, such as `Containers: sportsbook search`; the levels are {', '.join(LEVELS)}")
        )
    elif kind in GRAMMARS and LEVELS[level] != kind:
        problems.append((fence, f"a {level} diagram is drawn as a {LEVELS[level]}, not a {kind}"))

    if kind in GRAMMARS:
        if not HEADER.match(lines[0][1]):
            problems.append((lines[0][0], f"`{lines[0][1]}` {HOUSE}"))
        found, boxes = GRAMMARS[kind](lines[1:])
        problems += found
        if boxes > MAX_BOXES:
            problems.append((fence, f"has {boxes} boxes; the limit is {MAX_BOXES}, so split it or zoom in a level"))
        texts = [text for _, text in lines]
        if any(text.endswith(":::external") for text in texts) and DASHED not in texts:
            problems.append((fence, f"has an :::external box, so add the line `{DASHED}` to draw it dashed"))
    else:
        problems.append((fence, f"`{kind}` is not an allowed type; use flowchart, sequenceDiagram, stateDiagram-v2 or classDiagram"))

    key = re.search(r"^\s*\*\*Key:\*\*", following, re.MULTILINE)
    after_key = following[key.end() if key else 0 :]
    words = re.search(r"^\s*\*\*In words:\*\*", after_key, re.MULTILINE)
    if not key:
        problems.append((fence, "needs a paragraph starting `**Key:**` after it, saying what each shape and line means"))
    elif not after_key[: words.start() if words else None].strip():
        problems.append((fence, "the `**Key:**` after it is empty; say what each shape and line means"))
    if not words:
        problems.append((fence, "needs a text version starting `**In words:**` after the key, for readers who cannot see the picture"))
    elif not after_key[words.end() :].strip():
        problems.append((fence, "the `**In words:**` text version is empty; write out what the picture shows"))
    return problems


def main() -> int:
    problems = []
    checked = 0
    for path in markdown_files():
        text = outside_code(path.read_text(encoding="utf-8"))
        read = set()
        for block in BLOCK.finditer(text):
            read.add(block.start())
            found = check(block.group(3), text.count("\n", 0, block.start()) + 1, block.group(4))
            if found is not None:
                checked += 1
                problems += [f"{path.relative_to(ROOT)}:{number}: {message}" for number, message in sorted(found)]
        problems += [
            f"{path.relative_to(ROOT)}:{text.count(chr(10), 0, opener.start()) + 1}: "
            "a Mermaid fence the check cannot read; put ```mermaid on a line of its own, outside any blockquote"
            for opener in FENCE.finditer(text)
            if opener.start() not in read
        ]
    for problem in problems:
        print(problem)
    print(f"{checked} architecture diagrams checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
