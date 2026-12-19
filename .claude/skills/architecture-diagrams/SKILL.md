---
name: architecture-diagrams
description: Use when drawing, revising or reviewing a diagram of a system, a library or a request in this repo's Markdown (an article, a README, a design note, a search note) - architecture, C4 context, containers or components, class structure, a sequence of calls, a state machine, or any Mermaid block that explains how parts fit together
---

# Architecture diagrams

A reader should be able to cover the prose and still say what the picture shows: what each box is, what travels along each arrow, and how far in the picture is zoomed. The rules below come from the [C4 model](https://c4model.com/) and exist to make that true. `python3 scripts/check-diagrams.py` enforces the ones a script can see; the rest are yours.

This skill is for diagrams of structure and behaviour. The steps of an algorithm on a data structure are an animation recorded from the real code (see "Adding an animation" in `CONTRIBUTING.md`), or a plain untitled flowchart, which the check leaves alone.

## 1. Pick one question, then one type

Write down the single question the picture answers. If you need "and", you need two pictures.

| The question | Level in the title | Mermaid type |
|---|---|---|
| Who uses this system, and what outside systems does it talk to? | `Context` | `flowchart` |
| What runs, what stores data, and how do they talk? | `Containers` | `flowchart` |
| What are the parts inside one of those, and how do they work together? | `Components` | `flowchart` |
| Which classes are involved, and how are they related? | `Code` | `classDiagram` |
| What happens, in order, for one request? | `Sequence` | `sequenceDiagram` |
| What stages does one thing pass through, and what moves it on? | `States` | `stateDiagram-v2` |

A container is something that runs or stores data on its own: a service, a database, a queue, a browser app. For a library, the containers level is rarely useful: go from Context (the library and the application that calls it) to Components (its main parts).

Start at the widest level the reader has not yet seen. Zoom in with a new diagram, and say in the prose which box of the last one it opens up.

## 2. The rules

1. **Title: level and scope.** Mermaid front matter, in double quotes: `title: "Containers: sportsbook search"`. The scope is the thing the picture is of.
2. **One level per diagram.** A containers diagram has no classes in it; a context diagram has no databases belonging to your own system. People and outside systems belong on Context and Containers diagrams, because they show where the system's edge is; they are not a second level.
3. **Every box says what it is.** First line the name, second line (after `<br/>`) the technology for a thing that runs (`Java, Spring Boot`), or what it does for a person or an outside system (`sets the prices`). On a Context diagram the system itself is one box, and its second line says what it is for (`finds games to bet on`).
4. **Every box has a kind, and the kind has a shape.** The five kinds are in the table below. Do not invent a sixth or use a shape for decoration.
5. **Every arrow has a label: a verb and what travels.** `sends the search text`, `reads matching documents`, `publishes price changes`. Not `uses`, `calls` or `data`. One direction per arrow, drawn from the side that starts the exchange; in a flowchart a reply is not a second arrow unless the reply is the point. If an arrow needs "and" (`reads and writes`), use the wider verb or draw two. A sequence diagram draws each reply, dashed, because order is what it is for.
6. **Nine boxes at most.** A frame drawn round other boxes counts as one. Past nine, split by area or zoom in a level.
7. **Real names.** Name the technology or the class that is really there. For the sportsbook project the operator is invented: never a real operator's names, systems or data. When the whole design is invented as an example, say so in the prose and in the key.
8. **A sentence before.** Tell the reader what to look for: "Follow the search text from the app to the index; note that prices arrive by a different road."
9. **A key after.** A paragraph starting `**Key:**` that explains every shape and line style the picture uses, and nothing it does not use. Its last sentence is rule 11.
10. **A text version after the key.** A paragraph or list starting `**In words:**` that carries the same facts, for a reader using a screen reader or a small screen. If you cannot write it, the picture is not clear yet.
11. **Say what it is drawn from**, as the last sentence of the key. Drawn by hand from reading source: say so and link the source at a pinned tag. Only a figure replayed from a recorded trace may claim to show what the code did.

| Kind | Meaning | Written as |
|---|---|---|
| `person` | someone who uses the system | `id(["Name<br/>what they do"]):::person` |
| `internal` | software that is part of the system in the title | `id["Name<br/>technology"]:::internal` |
| `external` | software outside it, which we do not control | `id["Name<br/>what it does"]:::external` |
| `store` | where data rests: a database, an index, files | `id[("Name<br/>technology")]:::store` |
| `queue` | where messages wait: a topic, a queue, a stream | `id{{"Name<br/>technology"}}:::queue` |

## 3. The house syntax

The check reads only this subset of Mermaid, and reports any other line. One statement per line: no second statement after a semicolon, not even inside a label, and nothing on the first line after the type but a flowchart's direction. Open the block with ` ```mermaid ` on a line of its own (it may be indented under a list item, but not inside a blockquote); a fence the check cannot read is reported. Any titled Mermaid block is checked, and so is an untitled one of any type except a flowchart or a chart of data (`pie`, `gantt`, `timeline` and the like), so Mermaid's own `C4Context` and `architecture-beta` types are reported: use the four types above. A Mermaid block shown as an example inside another code block (a four-backtick `markdown` fence, say) is not read.

- **Flowcharts.** One box per line, in the forms above, with the boxes above the arrows (the check wants every box declared, though not where). Arrows one per line as `a -->|label| b`; `-.->` for something that happens later or in the background, `==>` for the main path if one needs picking out. `subgraph id["Name"]` … `end` draws the boundary of the system; an arrow goes to a box inside the frame, never to the frame itself. `direction` and `%%` comments are allowed. A diagram with an `:::external` box must carry the line `classDef external stroke-dasharray: 5 5`, since a dashed border is all that tells it from an internal one; no other `classDef`. A flowchart cannot show order: if "first this, then that" matters, add a sequence diagram. No chained arrows (`a --> b --> c`), no boxes declared inside an arrow line, no `click`, no `style`.
- **Sequence diagrams.** Declare each `participant` or `actor` first (`participant api as Search API`). Every message has text after a colon. Arrows: `->>` a request, `-->>` its reply, `-)` a message sent without waiting for a reply, `-x` one that fails. Name no participant after a keyword such as `par`, `opt` or `end`. A `Note` (`over`, `left of` or `right of`), `activate` or `deactivate` names only declared participants. `autonumber`, `Note`, `activate`, `deactivate`, `loop`, `alt`, `else`, `opt`, `par`, `and`, `rect`, `break`, `critical`, `option` and `end` are allowed.
- **State diagrams.** `state "Readable name" as id` for names with spaces. Every transition between two states has a label after a colon saying what causes it; the arrows from and to `[*]` need none. `state id {` … `}` groups states, and the group counts as a box.
- **Class diagrams.** Declare a class as `class Name` or `class Name {` … `}` with its members on the lines between; the check leaves the members alone. Every relation is on a line of its own between two plain names, with a label after a colon, read from left to right. `direction` and `note` are allowed. No generics (`List~T~`), backtick names, `<<interface>>` lines or members written as `Name : +method()`. Show only the members the prose talks about.

## 4. Templates

Copy the nearest one and change it. Each of these passes the check.

### Context, Containers or Components

At the Context level the system is a single box and everything else is a person or an outside system:

```mermaid
---
title: "Context: sportsbook search"
---
flowchart LR
    fan(["Customer<br/>looks for a game to bet on"]):::person
    search["Sportsbook search<br/>finds games to bet on"]:::internal
    feed["Odds feed<br/>supplies prices"]:::external

    fan -->|sends the search text| search
    feed -.->|publishes price changes| search
    classDef external stroke-dasharray: 5 5
```

**Key:** rounded box, a person; plain box, the system this guide is about; dashed box, software outside it. A solid arrow happens while the customer waits, a dotted arrow happens in the background. Drawn by hand from the design, not recorded from a running system.

**In words:** a customer sends search text to sportsbook search. Separately, an outside odds feed publishes price changes to it.

The Containers diagram then opens that one box. Follow the search text from the customer to the index; prices reach the index by a separate road.

```mermaid
---
title: "Containers: sportsbook search"
---
flowchart LR
    fan(["Customer<br/>looks for a game to bet on"]):::person
    feed["Odds feed<br/>supplies prices"]:::external
    subgraph search["Sportsbook search"]
        api["Search API<br/>Java, Spring Boot"]:::internal
        indexer["Indexer<br/>Java"]:::internal
        events{{"Price changes<br/>Kafka topic"}}:::queue
        index[("Search index<br/>OpenSearch")]:::store
    end

    fan -->|sends the search text| api
    api -->|runs the query| index
    feed -.->|publishes price changes| events
    indexer -.->|reads price changes| events
    indexer -.->|writes updated documents| index
    classDef external stroke-dasharray: 5 5
```

**Key:** rounded box, a person; plain box, software that is part of sportsbook search; dashed box, software outside it; hexagon, a queue of messages; cylinder, a data store. The large frame is the edge of the system. A solid arrow happens while the customer waits, a dotted arrow happens in the background. Drawn by hand from the design, not recorded from a running system.

**In words:**

- A customer sends search text to the Search API (Java, Spring Boot), which runs a query on the search index (OpenSearch).
- Separately, the outside odds feed publishes price changes to a Kafka topic.
- The Indexer (Java) reads those changes and writes updated documents to the search index.

### Sequence

Count the hops between the customer pressing Enter and the list appearing: there are two.

```mermaid
---
title: "Sequence: one search request"
---
sequenceDiagram
    autonumber
    actor fan as Customer
    participant api as Search API
    participant index as Search index
    fan->>api: sends the search text "kelce"
    api->>index: runs a match query on the name field
    index-->>api: returns the ten best events
    api-->>fan: returns the events with current prices
```

**Key:** a stick figure is a person and a box is software; time runs down the page. A solid arrow is a request and a dashed arrow is its reply. The numbers give the order. Drawn by hand from the design, not recorded from a running system.

**In words:**

1. The customer sends the search text "kelce" to the Search API.
2. The Search API runs a match query on the name field of the search index.
3. The index returns the ten best events.
4. The Search API returns them to the customer with current prices.

### States

A segment is never changed once written; watch how it leaves instead.

```mermaid
---
title: "States: the life of a Lucene segment"
---
stateDiagram-v2
    direction LR
    state "In memory" as buffered
    state "On disk" as flushed
    state "Being merged" as merging
    [*] --> buffered
    buffered --> flushed: a flush writes it out
    flushed --> merging: the merge policy selects it
    merging --> [*]
```

**Key:** each rounded box is a state a segment can be in; an arrow is a change of state, labelled with what causes it. The black dots are where a segment starts and ends. Drawn by hand as a template; check it against the Lucene source at a pinned tag before using it in an article.

**In words:** a segment starts in memory. A flush writes it to disk. Later the merge policy selects it for a merge, and when the merge finishes the segment is deleted, its documents now living in a larger one.

### Code

Three classes are enough to follow a document from `addDocument` to a file.

```mermaid
---
title: "Code: adding a document in Lucene"
---
classDiagram
    class IndexWriter {
        +addDocument(doc)
        +commit()
    }
    class DocumentsWriter
    class Codec
    IndexWriter --> DocumentsWriter : hands each document to
    DocumentsWriter ..> Codec : writes segment files with
```

**Key:** each box is a class, with only the methods this article discusses. A solid arrow means the class on the left holds the one on the right; a dashed arrow means it uses it. Read each label from left to right. Drawn by hand as a template; check it against the Lucene source at a pinned tag before using it in an article.

**In words:** `IndexWriter` hands each document to `DocumentsWriter`, which it holds. `DocumentsWriter` uses a `Codec` to write the segment files.

## 5. Before you finish

Run `python3 scripts/check-diagrams.py`, then read the diagram against this list, because the script cannot:

- Does it answer one question, and does the sentence before it say which?
- Is every box at the same level of zoom?
- Could a reader say what travels along each arrow without reading the prose?
- Does each arrow point from the side that starts the exchange?
- Does the key explain everything used and nothing else?
- Do the picture, the key, the text version and the prose agree, name for name?
- Is every name and technology one you have checked in the source or the design, at a pinned tag where it is a library?
- Does it say whether it is drawn by hand or recorded?
- Does it render? The check reads the text and never draws it. For an article, run `pnpm collect` and `pnpm build` from `site/` and look at the page; for any other file, look at it in a Mermaid preview before calling it done.

## Common mistakes

| Mistake | Fix |
|---|---|
| A database, three classes and a user in one picture | Two or three diagrams, one level each |
| Arrows labelled `uses`, `calls`, `HTTP` | Say what travels: `sends the search text` |
| Two arrows, there and back, for every call | One arrow from the caller; use a sequence diagram if replies matter |
| Colour or shape with no entry in the key | Remove it, or add it to the key |
| Twelve boxes because "it is all connected" | Split by area, or zoom in on one box |
| A title like "Architecture" or "Overview" | The level and the scope |
| A diagram of Lucene drawn from memory | Open the source at a pinned tag first; anything unchecked goes in the topic's `NOTES.md` under "Loose ends" |
