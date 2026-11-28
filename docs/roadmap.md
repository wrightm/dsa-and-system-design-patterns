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

In the order Michael gave. Chapter counts were read from the course pages on 2026-11-28. One chapter a week, with a catch-up week about every sixth week.

| Track | Course | Chapters | Feeds | Estimated dates |
|---|---|---|---|---|
| A | Coding interview patterns | 19 | `data-structures/`, `algorithms/`, `challenges/` | 30 November 2026 to 9 May 2027 |
| B | Object-oriented design interview | 14 | `oo-design/`, `design-patterns/` | 10 May to August 2027 |
| C | System design interview | 28 | `system-design/`, `distributed-systems/`, `microservices-patterns/` | August 2027 to March 2028 |
| D | Machine learning system design interview | 11 | `machine-learning/` | April to June 2028 |
| E | Generative AI system design interview | 11 | `machine-learning/` (language models, retrieval) | July to September 2028 |

After track E, weekday topics come from the platform phase alone.

The work items for each day up to the May 2027 checkpoint are in [roadmap-daily.md](roadmap-daily.md). Each checkpoint writes the next six months of days; planning single days further ahead than that would be guesswork.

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

Where the tracks line up well: track C (system design) runs beside phases 2, 3a and 3b, and tracks D and E (machine learning) run just before and into phase 5. Where they do not: phase 2 needs vector topics while the weekday course is object-oriented design and then system design, so those weeks lean on feeder topics.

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
