# Architecture diagrams: the standard and how it is kept

Agreed with Michael on 2026-12-17, while planning the rebuild of his website.

## Why

The guides will explain systems and libraries (Lucene, OpenSearch, the sportsbook search project) to a reader who may be a peer or a hiring leader. A diagram that mixes levels, or whose arrows say nothing, costs that reader more than it gives. Michael asked for industry practice, clearly described to the reader, and for something that makes agents follow it.

## Goals

- Every diagram of a system, a library or a request follows the [C4 model](https://c4model.com/), with sequence and state diagrams for behaviour over time.
- A reader can say what each box is and what travels along each arrow without the surrounding prose.
- A reader who cannot see the picture loses nothing.
- An agent or a person drawing a diagram is told the rules at the moment they draw, and a wrong diagram fails a check.

## Not goals

- How diagrams look on the new site. Mermaid's own look stands for now; the lab-notebook styling belongs to the site build.
- Steppable diagrams replayed from recorded request hops. That is the second tier, built with the site's figure kit.
- Diagrams of an algorithm's steps. Those are animations recorded from real code, or plain untitled flowcharts.

## Approaches

1. **A rule in `CLAUDE.md` only.** Always in view, but too short to carry templates, and nothing fails when it is ignored.
2. **A skill only.** Holds the method and the templates, but is only read when an agent recognises the moment, and nothing fails when it is not.
3. **A check only.** Fails a wrong diagram, but can only see syntax: not a mixed level, not a false label.
4. **All three** (chosen). The rule points at the skill, the skill teaches, the check catches what slips through. Each covers the gap of the others.

## The rules

One question and one level per diagram; a title of level and scope; every box with a kind (person, internal, external, store, queue), the shape of that kind and a second line saying what it is; every arrow labelled with a verb and what travels; nine boxes at most, a frame counting as one; a sentence before; a `**Key:**` and an `**In words:**` text version after, neither of them empty; and an honest statement of whether it is drawn by hand or recorded. The full text is in `.claude/skills/architecture-diagrams/SKILL.md`.

## The parts

- **Rule:** the "Diagrams" section of `CLAUDE.md`, and "Drawing an architecture diagram" in `CONTRIBUTING.md` for people.
- **Skill:** `.claude/skills/architecture-diagrams/SKILL.md`: how to choose a type, the rules, the house subset of Mermaid, a template of each type, and a checklist for what the script cannot see.
- **Check:** `scripts/check-diagrams.py`, run in the `java build` job and listed as a gate in `scripts/check-docs.py`. The skill's own templates are checked by it, so they cannot drift from the rules.

## Calls made while building (Claude's, not Michael's)

- **What counts as an architecture diagram:** a Mermaid block with a title in its front matter, or an untitled block of any type except a flowchart or a chart of data (pie, gantt, timeline and the like). An untitled flowchart is left alone, so the hash map article's algorithm flowcharts still pass; an untitled `C4Context` or `architecture-beta` block is reported.
- **A strict subset of Mermaid.** The check reports any line it does not recognise, rather than guessing. This rules out chained arrows and boxes declared inside an arrow line. In a class diagram the members between a class's braces are the one thing left unread.
- **Type follows level:** Context, Containers and Components are flowcharts; Code is a class diagram. Mermaid's own C4 diagram type is not used: Mermaid's documentation called it experimental when last read (not rechecked against the pinned 12.3.0), and it gives little control over layout.
- **Internal and external boxes share a shape**; the template tells them apart with a dashed border and the system's frame, and the key says so.

## What the check cannot see

A mixed level, a label that is untrue, an arrow pointing the wrong way, a key that does not match the picture, or a missing sentence before the diagram. The skill's checklist and the reviewer cover these.

## Later

- A one-line rule in the new site's repo pointing at this standard.
- A sibling skill for figures (which library to use when), once the site design is written.
