"""Tests for scripts/check-diagrams.py."""

from __future__ import annotations

import unittest

from support import REPO, TempRepoTest, captured, load, run_as_script

diagrams = load("check-diagrams.py")

KEY = "**Key:** rounded box, a person; plain box, software; cylinder, a data store."
WORDS = "**In words:**\n\n- A customer sends a search request to the search API."
HOUSE = "is not in the house style; see .claude/skills/architecture-diagrams/SKILL.md"

CONTAINERS = """\
---
title: "Containers: sportsbook search"
---
flowchart LR
    %% the people and systems outside the boundary come first
    fan(["Customer<br/>searches from the app"]):::person
    subgraph search["Sportsbook search"]
        direction TB
        api["Search API<br/>Java, Spring Boot"]:::internal
        index[("Search index<br/>OpenSearch")]:::store
        events{{"Event stream<br/>Kafka"}}:::queue
    end
    feed["Odds feed<br/>outside supplier"]:::external

    fan -->|sends a search request| api
    api ==>|runs the query| index
    feed -.->|publishes price changes| events
    classDef external stroke-dasharray: 5 5"""

SEQUENCE = """\
---
title: "Sequence: one search request"
---
sequenceDiagram
    autonumber
    actor fan as Customer
    participant api as Search API
    participant index
    fan->>+api: sends the search text
    api-)index: runs the query
    index-->>api: returns the ten best matches
    Note over api,index: both hops are HTTP
    alt nothing matched
        api--xfan: returns an empty list
    else
        api-->>-fan: returns the matches
    end"""

STATES = """\
---
title: "States: the life of a segment"
---
stateDiagram-v2
    direction LR
    state "Held in memory" as buffered
    state merging {
    }
    note right of buffered: not yet searchable
    [*] --> buffered
    buffered --> flushed: flush writes it to disk
    flushed --> merging: the merge policy picks it
    merging --> [*]"""

CODE = """\
---
title: "Code: writing a document"
---
classDiagram
    class IndexWriter {
        +addDocument(doc)
    }
    class Codec
    IndexWriter --> DocumentsWriter : hands each document to
    DocumentsWriter "1" ..> "many" Codec : writes segments with"""


def fenced(block: str, key: str = KEY, words: str = WORDS) -> str:
    return f"# A\n\nBefore.\n\n```mermaid\n{block}\n```\n\n{key}\n\n{words}\n"


class CheckDiagramsTest(TempRepoTest):
    module = diagrams

    def check(self) -> tuple[int, list[str]]:
        return captured(diagrams.main)

    def problems(self, block: str, **parts: str) -> list[str]:
        self.write("a.md", fenced(block, **parts))
        code, printed = self.check()
        self.assertEqual(code, 1 if printed[:-1] else 0)
        return printed[:-1]

    # What passes

    def test_a_diagram_of_each_allowed_type_passes(self):
        for name, block in (("containers", CONTAINERS), ("sequence", SEQUENCE), ("states", STATES), ("code", CODE)):
            self.write(f"{name}.md", fenced(block))
        self.assertEqual(self.check(), (0, ["4 architecture diagrams checked, 0 problems"]))

    def test_a_flowchart_with_no_title_is_not_an_architecture_diagram(self):
        self.write("a.md", "```mermaid\nflowchart LR\n    K[\"key\"] --> H[\"hash\"]\n```\n")
        self.assertEqual(self.check(), (0, ["0 architecture diagrams checked, 0 problems"]))

    def test_an_empty_block_and_other_code_are_ignored(self):
        self.write("a.md", "```mermaid\n```\n\n```java\nint a = 1;\n```\n")
        self.assertEqual(self.check(), (0, ["0 architecture diagrams checked, 0 problems"]))

    def test_a_diagram_indented_inside_a_list_is_still_checked(self):
        indented = "\n".join("  " + line for line in f"```mermaid\n{SEQUENCE}\n```\n\n{KEY}\n\n{WORDS}".split("\n"))
        self.write("a.md", f"- A step:\n\n{indented}\n")
        self.assertEqual(self.check(), (0, ["1 architecture diagrams checked, 0 problems"]))

    def test_generated_and_vendored_folders_are_skipped(self):
        for folder in ("node_modules/x", "build", "site/content", "site/content-src", "site/test"):
            self.write(f"{folder}/a.md", "```mermaid\nsequenceDiagram\n```\n")
        self.assertEqual(self.check(), (0, ["0 architecture diagrams checked, 0 problems"]))

    # Title, type, key and text version

    def test_a_sequence_state_or_class_diagram_needs_a_title(self):
        for kind in ("sequenceDiagram", "stateDiagram-v2", "classDiagram"):
            with self.subTest(kind=kind):
                self.assertEqual(
                    self.problems(kind),
                    ['a.md:5: needs a title in its front matter, such as `title: "Sequence: one search request"`'],
                )

    def test_front_matter_with_no_title_is_reported(self):
        self.assertEqual(
            self.problems("---\nconfig:\n  look: classic\n---\nsequenceDiagram")[0][:27], "a.md:5: needs a title in it"
        )

    def test_a_title_must_be_in_double_quotes(self):
        block = CONTAINERS.replace('"Containers: sportsbook search"', "Containers: sportsbook search")
        self.assertEqual(
            self.problems(block),
            ["a.md:5: put the title in double quotes; Mermaid cannot read a bare title with a colon in it"],
        )

    def test_a_title_must_start_with_a_level_and_name_a_scope(self):
        expected = [
            "a.md:5: the title must be a level and a scope, such as `Containers: sportsbook search`;"
            " the levels are Context, Containers, Components, Code, Sequence, States"
        ]
        for title in ("How search works", "Overview: search", "Containers:", "Containers: "):
            with self.subTest(title=title):
                self.assertEqual(self.problems(CONTAINERS.replace("Containers: sportsbook search", title)), expected)

    def test_the_level_decides_the_type_of_diagram(self):
        self.assertEqual(
            self.problems(SEQUENCE.replace("Sequence:", "Containers:")),
            ["a.md:5: a Containers diagram is drawn as a flowchart, not a sequenceDiagram"],
        )

    def test_a_type_outside_the_allowed_ones_is_reported_once(self):
        self.assertEqual(
            self.problems('---\ntitle: "Containers: search"\n---\ngraph LR\n    a --> b'),
            ["a.md:5: `graph` is not an allowed type; use flowchart, sequenceDiagram, stateDiagram-v2 or classDiagram"],
        )

    def test_a_titled_block_with_nothing_drawn_is_reported(self):
        self.assertEqual(
            self.problems('---\ntitle: "Containers: search"\n---')[0][:42], "a.md:5: `` is not an allowed type; use flo"
        )

    def test_a_key_and_a_text_version_must_follow_the_diagram(self):
        self.assertEqual(
            self.problems(SEQUENCE, key="Some other paragraph.", words="And another."),
            [
                "a.md:5: needs a paragraph starting `**Key:**` after it, saying what each shape and line means",
                "a.md:5: needs a text version starting `**In words:**` after the key, for readers who cannot see the picture",
            ],
        )

    def test_the_key_of_a_later_section_or_diagram_does_not_count(self):
        for between in ("## Next section", "```mermaid\nflowchart LR\n```", "---", "Other\n=====", "   ## Indented"):
            with self.subTest(between=between):
                self.write("a.md", f"```mermaid\n{SEQUENCE}\n```\n\n{between}\n\n{KEY}\n\n{WORDS}\n")
                self.assertEqual(self.check()[1][-1], "1 architecture diagrams checked, 2 problems")

    # Flowcharts: context, containers and components

    def test_a_box_needs_a_kind_from_the_key(self):
        expected = "a.md:14: box api needs a kind: :::person, :::internal, :::external, :::store or :::queue"
        for kind in ("", ":::service"):
            with self.subTest(kind=kind):
                block = CONTAINERS.replace('"Search API<br/>Java, Spring Boot"]:::internal', f'"Search API<br/>Java, Spring Boot"]{kind}')
                self.assertEqual(self.problems(block), [expected])

    def test_the_shape_of_a_box_must_match_its_kind(self):
        block = CONTAINERS.replace('index[("Search index<br/>OpenSearch")]', 'index["Search index<br/>OpenSearch"]')
        self.assertEqual(self.problems(block), ['a.md:15: box index is a store, which is drawn as index[("...")]:::store'])

    def test_a_box_says_what_it_is_on_a_second_line(self):
        block = CONTAINERS.replace("Search API<br/>Java, Spring Boot", "Search API")
        self.assertEqual(
            self.problems(block),
            ["a.md:14: box api needs a second line after `<br/>` saying what it does or what it runs on"],
        )

    def test_every_arrow_needs_a_label(self):
        expected = ["a.md:20: the arrow from fan to api needs a label: a verb and what travels, as in `a -->|sends the query| b`"]
        for arrow in ("fan --> api", "fan -->|| api", "fan -->|  | api"):
            with self.subTest(arrow=arrow):
                self.assertEqual(self.problems(CONTAINERS.replace("fan -->|sends a search request| api", arrow)), expected)

    def test_an_arrow_must_join_declared_boxes(self):
        block = CONTAINERS.replace("api ==>|runs the query| index", "api ==>|runs the query| idx")
        self.assertEqual(self.problems(block), ["a.md:21: idx is used but never declared as a box"])

    def test_a_flowchart_line_outside_the_house_style_is_reported(self):
        block = CONTAINERS + '\n    api --> index --> events\n    click api "https://example.org"'
        self.assertEqual(
            self.problems(block),
            [f"a.md:24: `api --> index --> events` {HOUSE}", f'a.md:25: `click api "https://example.org"` {HOUSE}'],
        )

    def test_an_outside_box_needs_the_dashed_border_the_key_describes(self):
        dashed = "\n    classDef external stroke-dasharray: 5 5"
        self.assertEqual(
            self.problems(CONTAINERS.replace(dashed, "")),
            ["a.md:5: has an :::external box, so add the line `classDef external stroke-dasharray: 5 5` to draw it dashed"],
        )
        self.assertEqual(self.problems(CONTAINERS.replace(dashed, "").replace(":::external", ":::internal")), [])

    def test_more_than_nine_boxes_is_too_many(self):
        # Five boxes and the frame round them, then three more.
        nine = CONTAINERS + "".join(f'\n    extra{n}["Service {n}<br/>Java"]:::internal' for n in range(3))
        self.assertEqual(self.problems(nine), [])
        ten = nine + '\n    extra3["Service 3<br/>Java"]:::internal'
        self.assertEqual(self.problems(ten), ["a.md:5: has 10 boxes; the limit is 9, so split it or zoom in a level"])

    def test_a_frame_counts_as_a_box(self):
        nine = CONTAINERS + "".join(f'\n    extra{n}["Service {n}<br/>Java"]:::internal' for n in range(3))
        self.assertEqual(
            self.problems(nine + "\n    subgraph more\n    end"), ["a.md:5: has 10 boxes; the limit is 9, so split it or zoom in a level"]
        )

    def test_the_key_and_the_text_version_cannot_be_empty(self):
        empty_key = "a.md:5: the `**Key:**` after it is empty; say what each shape and line means"
        empty_words = "a.md:5: the `**In words:**` text version is empty; write out what the picture shows"
        for key, words, expected in (
            ("**Key:**", WORDS, [empty_key]),
            ("**Key:**   ", WORDS, [empty_key]),
            (KEY, "**In words:**", [empty_words]),
            (KEY, "**In words:**  \n", [empty_words]),
            # main() sorts the messages on one line, so these come out alphabetically.
            ("**Key:**", "**In words:**", [empty_words, empty_key]),
            ("**Key:**\n\nrounded box, a person.", WORDS, []),
        ):
            with self.subTest(key=key, words=words):
                self.assertEqual(self.problems(SEQUENCE, key=key, words=words), expected)

    # Sequence diagrams

    def test_a_message_needs_a_label(self):
        expected = ["a.md:15: the message from api to index needs a label after a colon"]
        for message in ("api-)index", "api-)index:", "api-)index:   "):
            with self.subTest(message=message):
                self.assertEqual(self.problems(SEQUENCE.replace("api-)index: runs the query", message)), expected)

    def test_a_message_must_join_declared_participants(self):
        block = SEQUENCE.replace("    participant index\n", "")
        self.assertEqual(
            self.problems(block),
            [
                "a.md:14: index is used but never declared with `participant` or `actor`",
                "a.md:15: index is used but never declared with `participant` or `actor`",
                "a.md:16: index is used but never declared with `participant` or `actor`",
            ],
        )

    def test_a_sequence_line_outside_the_house_style_is_reported(self):
        self.assertEqual(self.problems(SEQUENCE + "\n    create participant cache"), [f"a.md:23: `create participant cache` {HOUSE}"])

    def test_more_than_nine_participants_is_too_many(self):
        block = SEQUENCE + "".join(f"\n    participant p{n}" for n in range(7))
        self.assertEqual(self.problems(block), ["a.md:5: has 10 boxes; the limit is 9, so split it or zoom in a level"])

    # State diagrams

    def test_a_transition_between_two_states_needs_a_label(self):
        expected = ["a.md:16: the transition from buffered to flushed needs a label after a colon saying what causes it"]
        for transition in ("buffered --> flushed", "buffered --> flushed:", "buffered --> flushed: "):
            with self.subTest(transition=transition):
                block = STATES.replace("buffered --> flushed: flush writes it to disk", transition)
                self.assertEqual(self.problems(block), expected)

    def test_a_state_line_outside_the_house_style_is_reported(self):
        self.assertEqual(self.problems(STATES + "\n    flushed -> merging"), [f"a.md:19: `flushed -> merging` {HOUSE}"])

    def test_more_than_nine_states_is_too_many(self):
        block = STATES + "".join(f'\n    state "Extra {n}" as s{n}' for n in range(7))
        self.assertEqual(self.problems(block), ["a.md:5: has 10 boxes; the limit is 9, so split it or zoom in a level"])

    # Class diagrams

    def test_a_relation_between_classes_needs_a_label(self):
        expected = ["a.md:14: the relation from IndexWriter to DocumentsWriter needs a label after a colon"]
        for relation in ("IndexWriter --> DocumentsWriter", "IndexWriter --> DocumentsWriter :", "IndexWriter --> DocumentsWriter :  "):
            with self.subTest(relation=relation):
                block = CODE.replace("IndexWriter --> DocumentsWriter : hands each document to", relation)
                self.assertEqual(self.problems(block), expected)

    def test_more_than_nine_classes_is_too_many(self):
        block = CODE + "".join(f"\n    class Extra{n}" for n in range(7))
        self.assertEqual(self.problems(block), ["a.md:5: has 10 boxes; the limit is 9, so split it or zoom in a level"])


    # Found in review: ways a diagram used to slip past

    def test_front_matter_with_trailing_spaces_is_still_read(self):
        block = SEQUENCE.replace('---\ntitle: "Sequence:', '--- \ntitle: "Containers:').replace("\n---\nseq", "\n---  \nseq")
        self.assertEqual(self.problems(block), ["a.md:5: a Containers diagram is drawn as a flowchart, not a sequenceDiagram"])

    def test_empty_front_matter_gives_no_title(self):
        self.assertEqual(self.problems("---\n---\nsequenceDiagram")[0][:27], "a.md:5: needs a title in it")
        self.assertEqual(self.problems("---\n---\nflowchart LR"), [])

    def test_front_matter_that_is_never_closed_is_reported(self):
        self.assertEqual(
            self.problems('---\ntitle: "Sequence: one request"\nsequenceDiagram'),
            ["a.md:5: the front matter opened with `---` is never closed with a second `---`"],
        )

    def test_another_spelling_of_a_state_or_class_diagram_is_still_checked(self):
        for kind in ("stateDiagram", "classDiagram-v2"):
            with self.subTest(kind=kind):
                self.assertEqual(
                    self.problems(f"{kind}\n    a --> b"),
                    [
                        f"a.md:5: `{kind}` is not an allowed type; use flowchart, sequenceDiagram, stateDiagram-v2 or classDiagram",
                        'a.md:5: needs a title in its front matter, such as `title: "Sequence: one search request"`',
                    ],
                )

    def test_a_relation_with_no_spaces_round_its_arrow_is_still_read(self):
        block = CODE.replace("IndexWriter --> DocumentsWriter : hands each document to", "IndexWriter-->DocumentsWriter")
        self.assertEqual(self.problems(block), ["a.md:14: the relation from IndexWriter to DocumentsWriter needs a label after a colon"])
        crowded = CODE + "".join(f"\n    Codec<|--Extra{n}:is extended by" for n in range(7))
        self.assertEqual(self.problems(crowded), ["a.md:5: has 10 boxes; the limit is 9, so split it or zoom in a level"])

    def test_every_end_of_a_relation_is_read(self):
        block = CODE + "\n    Codec <|-- Lucene104Codec : is extended by\n    IndexWriter o-- Codec : keeps one\n    Codec --* IndexWriter : is part of"
        self.assertEqual(self.problems(block), [])

    def test_a_message_from_something_named_like_a_keyword_is_still_a_message(self):
        self.assertEqual(
            self.problems(SEQUENCE + "\n    par->>api"),
            [
                "a.md:23: par is used but never declared with `participant` or `actor`",
                "a.md:23: the message from par to api needs a label after a colon",
            ],
        )
        self.assertEqual(
            self.problems(STATES + "\n    note --> flushed"),
            ["a.md:19: the transition from note to flushed needs a label after a colon saying what causes it"],
        )

    def test_only_the_dashed_border_may_style_an_outside_box(self):
        self.assertEqual(
            self.problems(CONTAINERS.replace("stroke-dasharray: 5 5", "fill:#fff")),
            [
                "a.md:5: has an :::external box, so add the line `classDef external stroke-dasharray: 5 5` to draw it dashed",
                f"a.md:23: `classDef external fill:#fff` {HOUSE}",
            ],
        )

    def test_a_box_must_close_with_the_bracket_it_opened_with(self):
        block = CONTAINERS.replace('index[("Search index<br/>OpenSearch")]', 'index[("Search index<br/>OpenSearch"])')
        self.assertEqual(self.problems(block), ["a.md:15: box index opens with `[(`, so it closes with `)]`"])

    def test_the_second_line_of_a_box_cannot_be_empty(self):
        expected = ["a.md:14: box api needs a second line after `<br/>` saying what it does or what it runs on"]
        for label in ("Search API<br/>", "Search API<br/>  ", "<br/>Java"):
            with self.subTest(label=label):
                self.assertEqual(self.problems(CONTAINERS.replace("Search API<br/>Java, Spring Boot", label)), expected)

    def test_any_spelling_of_the_line_break_is_read(self):
        for line_break in ("<br>", "<br />", "<BR/>"):
            with self.subTest(line_break=line_break):
                self.assertEqual(self.problems(CONTAINERS.replace("Search API<br/>", f"Search API{line_break}")), [])

    def test_a_state_that_holds_other_states_counts_as_a_box(self):
        block = STATES + "".join(f"\n    state group{n} {{\n    }}" for n in range(7))
        self.assertEqual(self.problems(block), ["a.md:5: has 10 boxes; the limit is 9, so split it or zoom in a level"])

    def test_the_text_version_comes_after_the_key(self):
        self.assertEqual(
            self.problems(SEQUENCE, key=WORDS, words=KEY),
            ["a.md:5: needs a text version starting `**In words:**` after the key, for readers who cannot see the picture"],
        )


    # Found in the second review

    def test_a_fence_written_another_way_is_still_found(self):
        for opener, closer in (("\t```mermaid", "\t```"), ("~~~mermaid", "~~~"), ("````mermaid", "````"), ("```mermaid title=x", "```")):
            with self.subTest(opener=opener):
                self.write("a.md", f"- A step:\n\n{opener}\n\tsequenceDiagram\n{closer}\n")
                self.assertEqual(self.check()[1][-1], "1 architecture diagrams checked, 3 problems")

    def test_a_fence_the_check_cannot_read_is_reported(self):
        for opener in ("> ```mermaid", "``` mermaid", "```Mermaid"):
            with self.subTest(opener=opener):
                self.write("a.md", f"Text.\n\n{opener}\n> sequenceDiagram\n> ```\n")
                self.assertEqual(
                    self.check(),
                    (
                        1,
                        [
                            "a.md:3: a Mermaid fence the check cannot read; put ```mermaid on a line of its own, outside any blockquote",
                            "0 architecture diagrams checked, 1 problems",
                        ],
                    ),
                )

    def test_the_members_of_a_class_are_not_read_as_relations(self):
        block = CODE.replace("+addDocument(doc)", "+addDocument(doc)\n        left -- right\n        a..b")
        self.assertEqual(self.problems(block), [])

    def test_a_class_line_outside_the_house_style_is_reported(self):
        for line in ("List~T~ --> Codec", "class `My Class`", "Codec : +name()"):
            with self.subTest(line=line):
                self.assertEqual(self.problems(CODE + f"\n    {line}"), [f"a.md:16: `{line}` {HOUSE}"])

    def test_notes_and_a_direction_are_allowed_in_a_class_diagram(self):
        self.assertEqual(self.problems(CODE + '\n    direction LR\n    note for Codec "chosen per segment"'), [])

    def test_an_untitled_diagram_of_another_architecture_type_is_reported(self):
        for kind in ("C4Context", "architecture-beta", "block-beta", "erDiagram"):
            with self.subTest(kind=kind):
                self.assertEqual(
                    self.problems(f"{kind}\n    x"),
                    [
                        f"a.md:5: `{kind}` is not an allowed type; use flowchart, sequenceDiagram, stateDiagram-v2 or classDiagram",
                        'a.md:5: needs a title in its front matter, such as `title: "Sequence: one search request"`',
                    ],
                )

    def test_an_untitled_chart_is_not_an_architecture_diagram(self):
        for kind in ("pie", "sankey-beta", "xychart", "radar-beta", "treemap-beta", "packet-beta"):
            with self.subTest(kind=kind):
                self.assertEqual(self.problems(f'{kind}\n    "a": 1'), [])

    def test_a_class_left_open_is_reported(self):
        block = CODE.replace("        +addDocument(doc)\n    }\n", "        +addDocument(doc)\n")
        self.assertEqual(self.problems(block), ["a.md:10: class IndexWriter opens with `{` and is never closed with `}`"])

    def test_a_note_or_activation_must_name_a_declared_participant(self):
        self.assertEqual(
            self.problems(SEQUENCE + "\n    Note over ghost,api: hello\n    activate spook\n    Note right of api: fine"),
            [
                "a.md:23: ghost is used but never declared with `participant` or `actor`",
                "a.md:24: spook is used but never declared with `participant` or `actor`",
            ],
        )

    def test_a_title_in_single_quotes_gets_one_message(self):
        block = SEQUENCE.replace('"Sequence: one search request"', "'Sequence: one search request'")
        self.assertEqual(
            self.problems(block),
            ["a.md:5: put the title in double quotes; Mermaid cannot read a bare title with a colon in it"],
        )

    def test_a_title_nested_under_another_key_is_not_the_title(self):
        self.assertEqual(self.problems("---\nconfig:\n  title: 1\n---\nflowchart LR\n    a --> b"), [])

    def test_an_arrow_goes_to_a_box_and_not_to_the_frame(self):
        self.assertEqual(
            self.problems(CONTAINERS + "\n    fan -->|opens the app| search"),
            ["a.md:24: search is the frame round other boxes; draw the arrow to a box inside it"],
        )


    # Found by Copilot on the later commits

    def test_a_closing_fence_may_be_longer_than_the_opening_one(self):
        self.write("a.md", "```mermaid\nsequenceDiagram\n````\n\nAfter.\n")
        self.assertEqual(self.check()[1][-1], "1 architecture diagrams checked, 3 problems")

    def test_two_boxes_and_an_arrow_on_one_line_are_reported(self):
        line = 'api["API<br/>Java"]:::internal --> worker["Worker<br/>Java"]:::internal'
        self.assertEqual(self.problems(CONTAINERS + f"\n    {line}"), [f"a.md:24: `{line}` {HOUSE}"])

    def test_a_second_statement_after_a_semicolon_is_reported(self):
        for block, line in (
            (CONTAINERS, "direction LR; api --> index"),
            (CONTAINERS, 'subgraph more["More"]; api --> index'),
            (SEQUENCE, "loop each hit; api->>index"),
            (STATES, "direction LR; a --> b"),
            (STATES, "note right of flushed; a --> b"),
            (CODE, "direction LR; A --> B"),
            (CODE, 'note "x"; A --> B'),
        ):
            with self.subTest(line=line):
                self.assertEqual(self.problems(block + f"\n    {line}"), [f"a.md:{block.count(chr(10)) + 7}: `{line}` {HOUSE}"])

    def test_a_second_statement_hidden_in_a_label_is_reported(self):
        for block, line in (
            (SEQUENCE, "participant cache as Cache; ghost->>api: hi"),
            (SEQUENCE, "api->>index: runs the query; ghost->>api: hi"),
            (SEQUENCE, "Note over api: both; ghost->>api: hi"),
            (STATES, "flushed --> merging: picks it; ghost --> spook"),
            (CODE, "Codec --> IndexWriter : is used by; A --> B"),
        ):
            with self.subTest(line=line):
                self.assertEqual(self.problems(block + f"\n    {line}"), [f"a.md:{block.count(chr(10)) + 7}: `{line}` {HOUSE}"])

    # Found by Copilot on e022e48

    def test_a_statement_after_the_type_is_reported(self):
        for block, header in (
            (CONTAINERS, "flowchart LR; fan --> ghost"),
            (CONTAINERS, "flowchart LR fan --> ghost"),
            (SEQUENCE, "sequenceDiagram ghost->>api: hi"),
            (STATES, "stateDiagram-v2 a --> b"),
            (CODE, "classDiagram A --> B"),
        ):
            with self.subTest(header=header):
                kind = header.split()[0]
                written = block.replace(f"\n{kind}\n", f"\n{header}\n").replace("\nflowchart LR\n", f"\n{header}\n")
                self.assertEqual(self.problems(written), [f"a.md:9: `{header}` {HOUSE}"])

    def test_a_flowchart_may_name_any_direction_or_none(self):
        for header in ("flowchart", "flowchart TD", "flowchart BT"):
            with self.subTest(header=header):
                self.assertEqual(self.problems(CONTAINERS.replace("flowchart LR", header)), [])

    def test_a_frame_may_have_no_name_of_its_own(self):
        self.assertEqual(self.problems(CONTAINERS.replace('subgraph search["Sportsbook search"]', "subgraph search")), [])

    def test_an_example_inside_another_code_block_is_not_a_diagram(self):
        for opener, closer in (("````markdown", "````"), ("~~~text", "~~~~")):
            with self.subTest(opener=opener):
                self.write("a.md", f"{opener}\n```mermaid\nsequenceDiagram\n```\n{closer}\n\n```mermaid\nsequenceDiagram\n```\n")
                self.assertEqual(self.check()[1][-1], "1 architecture diagrams checked, 3 problems")


    def test_a_closing_fence_is_made_of_the_opening_character_only(self):
        self.write("a.md", f"```mermaid\n{SEQUENCE}\n```~\n\n{KEY}\n\n{WORDS}\n")
        self.assertEqual(
            self.check(),
            (
                1,
                [
                    "a.md:1: a Mermaid fence the check cannot read; put ```mermaid on a line of its own, outside any blockquote",
                    "0 architecture diagrams checked, 1 problems",
                ],
            ),
        )


class RealRepoTest(unittest.TestCase):
    def test_the_repo_itself_passes_and_the_skill_shows_one_of_each_type(self):
        code, printed = run_as_script("check-diagrams.py")
        self.assertEqual(code, 0, printed)
        skill = (REPO / ".claude" / "skills" / "architecture-diagrams" / "SKILL.md").read_text(encoding="utf-8")
        for kind in ("flowchart", "sequenceDiagram", "stateDiagram-v2", "classDiagram"):
            with self.subTest(kind=kind):
                self.assertIn(f"---\n{kind}", skill)


if __name__ == "__main__":
    unittest.main()
