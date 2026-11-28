# Roadmap

Drafted by Claude on 2026-11-28 from Michael's answers. A draft until he confirms it.

## The two projects

| | This repo | The search platform |
|---|---|---|
| When | Monday to Friday, two hours a day | Saturday and Sunday, about five hours |
| Aim | Ready for interview loops: coding, object-oriented design, system design | Open-source contributions and a search specialism |
| What | Course exercises, then the data structure or algorithm behind them built here | The 37-month build, compare and contribute plan |
| Who codes | Michael, with Claude walking him through it | Michael writes the core; Claude does scaffolding, harnesses, tests and review |
| Output | Solutions in `challenges/`, articles with tested Java and animations | Decision records, retrospectives, upstream pull requests |

One blog serves both: this site. Decision records and retrospectives from the platform are published here as their own section.

The platform plan itself lives in the platform repository once that exists. Until then its source is the context file exported on 2026-11-28.

## How the plan is kept

There is no calendar. [work-queue.md](work-queue.md) holds two ordered lists, one for weekdays and one for weekends, and each hour takes the next unticked item. A missed day is a missed day; nothing is moved.

Every weekday includes at least one coding problem. The first hour takes the next unticked Problem item, stepping over other items if it has to; the second hour takes the next unticked item of any kind.

Each finished item is ticked with its date. `python3 scripts/progress.py` reads those dates and prints how many items are done, the pace over the last four weeks, and the date each stage would finish at that pace. Claude runs it at the start of a sitting when asked, and at the end of every stage.

## Weekdays: interview preparation

Three stages, in this order. Each is finished before the next starts.

| Stage | Course | First hour | Second hour | Items | At ten a week |
|---|---|---|---|---|---|
| A | Coding interview patterns, 19 chapters, 101 problems | A new problem | The data structure or algorithm the last chapter rests on, built here; another problem when none is waiting | 161 | 16 weeks |
| B | Object-oriented design interview, 14 chapters | A stage A problem redone cold, timed | Each design attempted before its chapter is read, implemented in `oo-design/`, compared with the book; then the pattern it leaned on in `design-patterns/` | 114 | 12 weeks |
| C | System design interview, 28 chapters | A problem redone cold, timed | Each design worked cold in 45 minutes, compared with the chapter; then its key component built here | 206 | 21 weeks |

Starting on 30 November 2026 and never missing a day, stage A would end in March 2027, stage B in June 2027 and stage C in November 2027. Those dates are a ceiling on speed, not a forecast; the forecast is whatever `scripts/progress.py` prints.

Stage A covers, in course order: dynamic array, open-addressing hash set, linked list, LRU cache, cycle detection, ring buffer and deque, binary search, stacks and queues, binary heap, sweep line, prefix sums and the Fenwick tree, tree traversal, balanced search tree, trie, graph traversal, topological sort, union-find, shortest paths, backtracking, dynamic programming, greedy algorithms, merge sort and quicksort, quickselect, bit set, and exact integer arithmetic.

If stage A needs to go faster, the lever is the Topic items: a topic can stop after its tests, with no article.

## Weekends: the search platform and open source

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

Phases 0 and 1 are itemised in the work queue. Each later phase is itemised when the one before it ends.

The topics in the last column are written on weekends, as part of the phase that needs them, and only when writing one helps the platform work. They are not in the weekday list. Several return in weekday stage C (consistent hashing, bloom filter, skip list, inverted index), where the earlier weekend work is reused.

## Machine learning and generative AI

Not on a schedule. The two courses (Machine learning system design interview, 11 chapters, and Generative AI system design interview, 11 chapters) are read on weekends, a chapter at a time, when the platform or an upstream contribution needs what the chapter teaches. Articles that come out of them go in `machine-learning/`.

| Platform phase | What it is likely to need |
|---|---|
| 2, vectors and hybrid | Embeddings, nearest-neighbour search, evaluation of retrieval |
| 5, ranking, agents, cited answers | Learning to rank, language models, retrieval-augmented generation |
| 6, personalisation | Recommendation, two-tower models, bandits |

## Checkpoints

- At the end of each weekday stage and each platform phase: run `python3 scripts/progress.py`, note the pace, and decide whether anything in the next stage should be cut.
- If the weekdays fall behind, drop articles, not problems. If the weekends fall behind, cut in the order the platform plan gives.

## Still to decide

1. Employer policy on publishing the platform code and contributing to Lucene and OpenSearch.
2. Licence, name and visibility of the platform repository.
3. Language per platform phase.
4. How decision records reach this site: copied in at build time from the platform repository, or written here.
5. Whether the platform working agreement (Michael writes the core) is accepted as proposed.
