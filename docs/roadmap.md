# Roadmap

Drafted by Claude on 2026-11-28 from Michael's answers. A draft until he confirms it. Dates are estimates; the checkpoint in May 2027 rescales them against real hours.

## The two projects

| | This repo | The search platform |
|---|---|---|
| When | Monday to Friday, one hour a day | Saturday and Sunday, about five hours |
| What | Courses, and a deeper dive here into the topics they raise | The 37-month build, compare and contribute plan |
| Who codes | Michael, with Claude walking him through it | Michael writes the core; Claude does scaffolding, harnesses, tests and review |
| Output | Articles with tested Java and animations | Decision records, retrospectives, upstream pull requests |

One blog serves both: this site. Decision records and retrospectives from the platform are published here as their own section.

The platform plan itself lives in the platform repository once that exists. Until then its source is the context file exported on 2026-11-28.

## The weekday rhythm

One course chapter, then one topic from it taken further here.

| Day | Hour |
|---|---|
| Monday, Tuesday | The course chapter and its exercises. Solutions go in `challenges/`. |
| Wednesday to Friday | One topic from that chapter, built here: the version that fails, the real one, tests, questions logged in `NOTES.md`. |

An article with code, tests and an animation takes more than three hours, so expect one published article about every two weeks, not every week. Chapters that raise nothing new get no article.

**Choosing the topic.** First choice is whatever the chapter leaned on. About one topic in four is instead a feeder: something the current platform phase needs that weekend (listed per phase below).

## The weekday tracks

In the order Michael gave. Chapter counts are from Claude's memory of the courses and need checking against the course pages.

| Track | Course | Feeds | Estimated dates |
|---|---|---|---|
| A | Coding interview patterns (about 19 chapters) | `data-structures/`, `algorithms/`, `challenges/` | December 2026 to April 2027 |
| B | Object-oriented design interview | `oo-design/`, `design-patterns/` | May to July 2027 |
| C | System design interview | `system-design/`, `distributed-systems/`, `microservices-patterns/` | August to November 2027 |
| D | Machine learning system design interview | `machine-learning/` | December 2027 to March 2028 |
| E | Generative AI system design interview | `machine-learning/` (language models, retrieval) | April to July 2028 |

After track E, weekday topics come from the platform phase alone.

## The weekend phases

Month 1 of the platform plan is December 2026.

| Phase | Theme | Dates | Feeder topics to write here |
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

Where the tracks line up well: track C (system design) runs beside phases 2 and 3a, and tracks D and E (machine learning) finish just before phase 5 needs them. Where they do not: phase 2 needs vector topics while the weekday course is still object-oriented design, so those weeks lean on feeder topics.

## The next four weeks

| Week of | Weekdays | Weekend |
|---|---|---|
| 30 Nov 2026 | Merge the site and the machine-learning module. Coding patterns chapter 1. | Settle the platform's open decisions (below). Create its repository and GitHub project. |
| 7 Dec | Chapter 2. First topic built here with Claude walking through it. | Phase 0: load generator and latency harness. |
| 14 Dec | Chapter 3. Finish and publish the first new article. | Phase 0: relevance harness. |
| 21 Dec | Chapter 4, lighter over the holiday. | Phase 0: BM25 reference baseline with Pyserini. |

## Checkpoints

- Every three months: which phase gate passed, how many articles were published, what merged upstream.
- May 2027 (month 6): compare real hours with this plan and rescale both columns.
- If the weekdays fall behind, skip articles, not chapters. If the weekends fall behind, cut in the order the platform plan gives.

## Still to decide

1. Employer policy on publishing the platform code and contributing to Lucene and OpenSearch.
2. Licence, name and visibility of the platform repository.
3. Language per platform phase.
4. How decision records reach this site: copied in at build time from the platform repository, or written here.
5. Whether the platform working agreement (Michael writes the core) is accepted as proposed.
