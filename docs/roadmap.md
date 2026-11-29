# Roadmap

Drafted by Claude on 2026-11-28 from Michael's answers. A draft until he confirms it.

## Two plans

| | Weekday plan | Weekend plan |
|---|---|---|
| File | [weekday-plan.md](weekday-plan.md) | [weekend-plan.md](weekend-plan.md) |
| When | Monday to Friday, two hours a day | Saturday and Sunday |
| Aim | Ready for interview loops: coding, object-oriented design, system design | A search specialism: learning the open-source search projects and contributing to them |
| What | One hour of practice (a coding problem every day), one hour of learning and blog | The search platform's build, compare and contribute plan |
| Where | This repo | The platform's own repository, and upstream projects |
| Who codes | Michael, with Claude walking him through it | Michael writes the core; Claude does scaffolding, harnesses, tests and review |
| Output | Solutions in `challenges/`, articles with tested Java and animations | Decision records, retrospectives, upstream pull requests |

One blog serves both: this site. Decision records and retrospectives from the weekend work are published here as their own section.

The two plans are separate files and neither depends on the other's pace, but each has a section listing where it meets the other, so that nothing is built twice: weekdays build the general data structures, and weekends use them inside a search engine.

## How the plans are kept

There is no calendar. Each plan is an ordered list, and each hour takes the next unticked item of its list. A missed day is a missed day; nothing is moved.

Each finished item is ticked with its date. `python3 scripts/progress.py` reads those dates from both plans and prints how many items are done, the pace over the last four weeks, and the date each stage would finish at that pace. Claude runs it when asked where things stand, and at the end of every stage.

## Weekdays: interview preparation

Two lists run side by side, one hour a day each.

**Practice (`W`).** One coding problem every day: the 101 problems of the coding interview patterns course in order, then the same 101 again, cold and timed.

**Learning and blog (`L`).** Three stages, each finished before the next starts.

| Stage | What an hour is | Items |
|---|---|---|
| A | The data structure or algorithm behind each coding chapter, built here and written up | 60 |
| B | Object-oriented design: each design attempted before its chapter is read, implemented in `oo-design/`, compared with the book; then the pattern it leaned on in `design-patterns/`, and the same problem found in a real library | 68 |
| C | System design, in two tiers. Ten chapters in full: design cold, compare with the chapter, a mini project, the same part read in an open-source system, and the cloud services that would fill each box. Fifteen lighter: design cold, compare, and the key component built here | 123 |

The ten full chapters are rate limiter, consistent hashing, key-value store, unique ID generator, URL shortener, search autocomplete, news feed, message queue, gaming leaderboard and payment system. A mini project is one process, in memory, and reuses the structures from stage A; it needs no cloud account.

In stage A a topic waits until practice has finished its chapter. While it waits, the learning hour takes a second problem, so the two lists reach the end of the course together.

Starting on 30 November 2026 and never missing a day, the first pass of problems and stage A would end in March 2027, stage B in June 2027 and stage C in December 2027. Those dates are a ceiling on speed, not a forecast; the forecast is whatever `scripts/progress.py` prints.

Learning stage A covers, in course order: dynamic array, open-addressing hash set, linked list, LRU cache, cycle detection, ring buffer and deque, binary search, stacks and queues, binary heap, sweep line, prefix sums and the Fenwick tree, tree traversal, balanced search tree, trie, graph traversal, topological sort, union-find, shortest paths, backtracking, dynamic programming, greedy algorithms, merge sort and quicksort, quickselect, bit set, and exact integer arithmetic.

If the learning list falls behind practice, a topic can stop after its tests, with no article.

## Weekends: search and open source

Search and nothing else: learning the open-source search projects, contributing to them, and building the platform that makes the learning stick.

Month 1 of the platform plan is December 2026. The dates are the platform plan's own and move with the real pace.

| Phase | Theme | Planned dates | Topics it can feed to this site |
|---|---|---|---|
| 0 | Harnesses, data, blog | Dec 2026 to Jan 2027 | Percentiles and tail latency; open and closed load models |
| 1 | Storage and lexical search | Feb to May 2027 | LSM tree, bloom filter, skip list, B-tree, inverted index, BM25, WAND |
| 2 | Vectors and hybrid | Jun to Sep 2027 | k-means, product quantisation, HNSW, locality-sensitive hashing |
| 3a | Replication and sharding | Oct to Dec 2027 | Consistent hashing, vector clocks, quorums |
| 3b | Failure, consensus, transactions | Jan to Mar 2028 | Raft, MVCC, linearisability |
| 4 | Streaming and batch | Apr to Jun 2028 | The log, offsets and backpressure, idempotent writes |
| 5 | Ranking, agents, cited answers | Jul to Oct 2028 | Gradient boosted trees, attention, learning to rank |
| 6 | Personalisation | Nov 2028 to Jan 2029 | Two-tower embeddings, collaborative filtering, bandits |
| 7 | Service | Feb to Apr 2029 | Rate limiting, quotas, autoscaling signals |
| 8 | Engine depth | May to Aug 2029 | Column stores, expression evaluation |
| 9 | Platform | Sep to Dec 2029 | Hybrid logical clocks, load balancing, SIMD |

Phases 0 and 1 are itemised in the weekend plan. Each later phase is itemised when the one before it ends.

The topics in the last column are written on weekends, as part of the phase that needs them, and only when writing one helps the platform work. They are not in the weekday lists. Several return in weekday stage C (consistent hashing, bloom filter, skip list, inverted index), where the earlier weekend work is reused.

## Machine learning and generative AI

Not on a schedule. The two courses (Machine learning system design interview, 11 chapters, and Generative AI system design interview, 11 chapters) are read on weekends, a chapter at a time, when the platform or an upstream contribution needs what the chapter teaches. Articles that come out of them go in `machine-learning/`.

| Platform phase | What it is likely to need |
|---|---|
| 2, vectors and hybrid | Embeddings, nearest-neighbour search, evaluation of retrieval |
| 5, ranking, agents, cited answers | Learning to rank, language models, retrieval-augmented generation |
| 6, personalisation | Recommendation, two-tower models, bandits |

## Checkpoints

- At the end of each weekday stage and each platform phase: run `python3 scripts/progress.py`, note the pace, and decide whether anything in the next stage should be cut.
- If the weekdays fall behind, drop articles, not problems: the daily coding problem is the last thing to go. If the weekends fall behind, cut in the order the platform plan gives.

## Still to decide

1. Employer policy on publishing the platform code and contributing to Lucene and OpenSearch.
2. Licence, name and visibility of the platform repository.
3. Language per platform phase.
4. How decision records reach this site: copied in at build time from the platform repository, or written here.
5. Whether the platform working agreement (Michael writes the core) is accepted as proposed.
