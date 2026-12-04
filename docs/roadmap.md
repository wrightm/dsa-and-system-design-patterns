# Roadmap

Drafted by Claude on 2026-11-28 from Michael's answers. A draft until he confirms it.

## Two plans

| | Weekday plan | Weekend plan |
|---|---|---|
| File | [weekday-plan.md](weekday-plan.md) | [weekend-plan.md](weekend-plan.md) |
| When | Monday to Friday, two hours a day | Saturday and Sunday, four hours in all |
| Aim | Ready for interview loops: coding, object-oriented design, system design | A search specialism: a recognised contributor to Lucene and OpenSearch, in time a maintainer, with plugins of his own |
| What | One hour of practice (a coding problem every day), one hour of learning and blog | A crash course, then contributions upstream, with each topic studied when a problem needs it |
| Where | This repo | Upstream: Apache Lucene and the OpenSearch repositories. Notes, small builds and articles in this repo |
| Who codes | Michael, with Claude walking him through it | Michael writes everything that goes upstream; Claude explains, helps find issues and reviews locally |
| Output | Solutions in `challenges/`, articles with tested Java and animations | Merged pull requests, reviews, benchmarks, articles |

One blog serves both: this site.

The two plans are separate files and neither depends on the other's pace, but each has a section listing where it meets the other, so that nothing is built twice: weekdays build the general data structures, and at the weekend the same structures turn up inside Lucene and OpenSearch.

## How the plans are kept

There is no calendar. Each plan is an ordered list, and each hour takes the next unticked item of its list. A missed day is a missed day; nothing is moved.

Each finished item is ticked with its date. `python3 scripts/progress.py` reads those dates from both plans and prints how many items are done, the pace over the last four weeks, and the date each stage would finish at that pace. Claude runs it when asked where things stand, and at the end of every stage.

## Weekdays: interview preparation

Two lists run side by side, one hour a day each.

**Practice (`W`).** One coding problem every day: the 101 problems of the coding interview patterns course in order, then the same 101 again, cold and timed.

**Learning and blog (`L`).** Three stages, each finished before the next starts.

| Stage | What an hour is | Items |
|---|---|---|
| A | The data structure or algorithm behind each coding chapter, built here and written up | 61 |
| B | Object-oriented design: each design attempted before its chapter is read, implemented in `oo-design/`, compared with the book; then the pattern it leaned on in `design-patterns/`, and the same problem found in a real library | 68 |
| C | System design, in two tiers. Ten chapters in full: design cold, compare with the chapter, a mini project, the same part read in an open-source system, and the cloud services that would fill each box. Fifteen lighter: design cold, compare, and the key component built here | 123 |

The ten full chapters are rate limiter, consistent hashing, key-value store, unique ID generator, URL shortener, search autocomplete, news feed, message queue, gaming leaderboard and payment system. A mini project is one process, in memory, and reuses the structures from stage A; it needs no cloud account.

In stage A a topic waits until practice has finished its chapter. While it waits, the learning hour goes on the article in hand or on a second problem, so the two lists reach the end of the course at about the same time.

Counting from 30 November 2026 and never missing a day, the first pass of problems and stage A would end in March 2027, stage B in June 2027 and stage C in December 2027. Those dates are a ceiling on speed, not a forecast; the forecast is whatever `scripts/progress.py` prints.

Learning stage A covers, in course order: dynamic array, open-addressing hash set, linked list, LRU cache, cycle detection, ring buffer and deque, binary search, stacks and queues, binary heap, sweep line, prefix sums and the Fenwick tree, tree traversal, balanced search tree, trie, graph traversal, topological sort, union-find, shortest paths, backtracking, dynamic programming, greedy algorithms, merge sort and quicksort, quickselect, bit set, and exact integer arithmetic.

If the learning list falls behind practice, a topic can stop after its tests, with no article.

## Weekends: search and open source

The aim, in Michael's words: "to be a search world class expert and be a lead maintainer on Lucene and OpenSearch and build my own plugins."

The earlier plan, a search platform of his own built over 37 months, was dropped on 2026-11-28. The weekend now works upstream first: the output is merged pull requests in Lucene and OpenSearch, and learning serves that. It starts with a crash course on both architectures, then studies each topic in depth when an issue needs it. Search topics are not added to the weekday lists.

| Stage | Focus | Items | Passed when |
|---|---|---|---|
| 0 | Crash course and set-up: both systems built, run and mapped at a high level | 12 | He can draw the path of a document and of a query through both |
| 1 | First merges: small, well-specified changes in Lucene and `neural-search`, each after a small build of the topic it turns on (HNSW, rank fusion, a text chunker) or marked read only, and reviews inside those topics | 18 | Three pull requests merged, at least one in each project |
| 2 | Vectors: quantisation, `k-NN`, and FAISS through `k-NN`, on the HNSW built in stage 1. Builds of scalar and product quantisation, segments and filtered search, and reviews inside those topics | 29 | A merged change that needed a benchmark to justify it |
| 3 | Hybrid and distributed search; a first OpenSearch core change; his first plugin | later | His plugin runs on a released OpenSearch, and one core change is merged |
| 4 | AI search, learning to rank, personalisation | later | Set when stage 3 ends |
| 5 | Towards maintainer: owning an area, reviewing, release testing | later | Not his to decide: committers and maintainers are invited |

At two items a weekend with none missed, stages 0 to 2 take 30 weekends. From the first build on, one item in four is a review of someone else's pull request. That is a ceiling on speed, not a forecast.

Both projects have rules on AI assistance, so one rule holds for all upstream work: Michael writes the code, the pull request description and every reply; Claude never writes anything that is posted upstream. The detail, and the rest of the research behind this plan, is in [weekend-plan.md](weekend-plan.md).

## Machine learning and generative AI

Not on a schedule. The two courses (Machine learning system design interview, 11 chapters, and Generative AI system design interview, 11 chapters) are read on weekends, a chapter at a time, when an upstream contribution needs what the chapter teaches. Articles that come out of them go in `machine-learning/`.

| Weekend stage | What it is likely to need |
|---|---|
| 2, vectors | Embeddings, nearest-neighbour search, evaluation of retrieval |
| 4, AI search, ranking, personalisation | Learning to rank, language models, retrieval-augmented generation, recommendation |

## Checkpoints

- At the end of each weekday stage and each weekend stage: run `python3 scripts/progress.py`, note the pace, and decide whether anything in the next stage should be cut.
- If the weekdays fall behind, drop articles, not problems: the daily coding problem is the last thing to go. If the weekends fall behind, drop a whole change: the Contribute item together with the Study, Build and Article under it. Never keep a Contribute or Review item and drop the build it rests on. The stage write-ups go first, then Reviews, then changes.

## Still to decide

1. Whether the "real thing" sitting in object-oriented design stays: the item in each design that finds the same modelling problem in a real library.

Decided on 2026-11-29:

- Weekend notes live in `search/notes/`, one file per project, with one file per pull request reviewed in `search/notes/reviews/`.
- The weekdays have started. Michael began the coding patterns course on its own site before 30 November 2026; an item is ticked here once its solution is in `challenges/`.
- Every weekday topic ends with an article by default, with coding examples that support the article and his own learning. The rule above still holds: if the learning list falls behind practice, a topic can stop after its tests.

Decided on 2026-11-28: Michael is free to contribute to open source, so employer policy is no longer open; the questions about the platform's licence, name, language and decision records went with the platform.
