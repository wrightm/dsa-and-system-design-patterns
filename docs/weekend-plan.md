# Weekend plan

Drafted by Claude on 2026-11-28 from Michael's answers. A draft until he confirms it. The overview is in [roadmap.md](roadmap.md).

Saturday and Sunday, search and nothing else: learning the open-source search projects, contributing to them, and building the search platform that makes the learning stick. The work lives in its own repository; what is written up is published on this site. Monday to Friday have their own plan, [weekday-plan.md](weekday-plan.md).

- **One ordered list (`P`) and no dates.** One item is about half a weekend. A missed weekend is just a missed weekend.
- Michael writes the core; Claude does scaffolding, harnesses, tests and review.
- **Marking an item done:** tick it and add the date, like `- [x] P001 ... (done 2026-11-30)`. `python3 scripts/progress.py` reads those dates and reports the pace and where it leads.
- Machine learning and generative AI are read here, a chapter at a time, only when an item needs them.

## Where this meets the weekday plan

Weekdays build the general data structures; weekends use them inside a search engine. Before building something here, check whether the weekday plan has it, and reuse it.

| Weekend work | What the weekday plan gives it |
|---|---|
| Top-k collection, WAND, Block-Max WAND | Binary heap and quickselect (weekday learning A8, A17) |
| Posting lists, skipping, compression | Binary search (A6), bit set (A18) |
| Term dictionary | Trie (A12) |
| Memtable, B-tree store | Balanced search tree (A11); skip list (weekday stage C) |
| Compaction, segment merging | Merge sort (A17) |
| Bloom filters on segments | Hash set (A2); bloom filter (weekday stage C) |
| Phase 3a, replication and sharding | Consistent hashing and quorums (weekday stage C) |

If a weekend item needs a structure the weekday plan has not reached, build it here, write the article here, and tick nothing on the weekday list: the weekday item then reuses it. In the other direction, weekday system design chapters on search (autocomplete, email search, the web crawler) are a chance to explain weekend work at interview level.

## Phase 0: harnesses, data, blog

- [ ] P001 Settle the open decisions: employer policy, licence, repository name and visibility, language for phases 0 and 1, the working agreement.
- [ ] P002 Create the monorepo with its top-level layout, CI, the plan file and `decisions/`. Create the GitHub project with phase 0 broken into issues.
- [ ] P003 Read DDIA chapter 1. Write half a page of notes on which trade-offs the platform will have to make.
- [ ] P004 Load generator, closed loop: N workers each sending a request and waiting, against a stub server.
- [ ] P005 Latency recording in the harness: a histogram reporting p50, p99 and p999.
- [ ] P006 Open-loop mode: requests sent at a fixed arrival rate whether or not replies have come back.
- [ ] P007 Read DDIA chapter 2.
- [ ] P008 Overload experiment: run closed and open loop against a deliberately slow server. Run each twice and check p99 agrees within a few percent.
- [ ] P009 Write decision record 001, load model: closed or open loop.
- [ ] P010 Install Pyserini and run its MS MARCO passage BM25 baseline (about 8 GB of RAM, 15 GB of disk). Record the score.
- [ ] P011 Read the BEIR reference models paper. Download two BEIR datasets and record size and download time.
- [ ] P012 Relevance harness: load queries and judgements, compute recall and nDCG at 10.
- [ ] P013 Reproduce the toolkit's BM25 score with your harness from its run file. Write decision record 002, test collection.
- [ ] P014 Clone Lucene, build it and run its tests, following the contributing guide.
- [ ] P015 Set up luceneutil and complete one local benchmark run. No pull request yet.
- [ ] P016 Publish on this site: the project introduction and decision records 001 and 002 (Claude wires the new section). Set up the RSS feed and email list.
- [ ] P017 Phase 0 retrospective. Tick the phase 0 checklist. Approve or edit the LinkedIn introduction draft. Break phase 1 into issues.

## Phase 1: storage and lexical search

- [ ] P018 Read the FoundationDB summary's simulation section and start DDIA chapter 4.
- [ ] P019 The simulation layer first: interfaces for clock, disk and network, driven by one seeded scheduler.
- [ ] P020 Write-ahead log: a versioned record format, append and sync through the disk interface.
- [ ] P021 Recovery by replaying the log. A simulated kill during writes, replayed from its seed.
- [ ] P022 Memtable (a skip list) with put, get and delete markers.
- [ ] P023 Flush the memtable to a sorted file with a block index.
- [ ] P024 Read path across the memtable and sorted files, newest first, with a bloom filter per file.
- [ ] P025 Read the LSM-tree paper and the first week of Mini-LSM. Note where your design differs.
- [ ] P026 Leveled compaction.
- [ ] P027 Tiered compaction behind the same interface.
- [ ] P028 Measure write, read and space amplification for both compaction strategies.
- [ ] P029 Write decision record 003, compaction: leveled or tiered.
- [ ] P030 A B-tree store behind the same interface as the LSM engine (an existing library is allowed here).
- [ ] P031 Measure write throughput, read latency and space for both. Write decision record 004, storage structure.
- [ ] P032 Read DDIA chapter 5.
- [ ] P033 Change the log and segment formats and still read the old files.
- [ ] P034 The phase 1 crash test: kill during writes, no acknowledged data lost, replay exact from the seed.
- [ ] P035 Read DDIA chapter 3. Analyser and an in-memory inverted index in the engine.
- [ ] P036 Write the index as an immutable segment with variable-byte posting lists.
- [ ] P037 BM25 scoring by scoring every matching document.
- [ ] P038 Check your ranking against the phase 0 baseline with the relevance harness.
- [ ] P039 PForDelta-style and bitmap posting compression behind the same interface.
- [ ] P040 Measure index size and decode speed. Write decision record 005, posting compression.
- [ ] P041 Read the Block-Max WAND paper and the paper on how it reached Lucene.
- [ ] P042 WAND top-k evaluation.
- [ ] P043 Block-Max WAND.
- [ ] P044 Measure query latency at k of 10 and 1,000 for all three. Write decision record 006, top-k evaluation.
- [ ] P045 Phrase queries and filter queries.
- [ ] P046 A small query language parsed and compiled to an execution plan.
- [ ] P047 Find and prepare your first Lucene pull request: a test, a documentation fix or a luceneutil task.
- [ ] P048 Open the pull request. Note the date for a friendly reminder if there is no reply.
- [ ] P049 Tick the phase 1 checklist and write the phase 1 retrospective.
- [ ] P050 Checkpoint: run `python3 scripts/progress.py`, compare both plans, and break phase 2 into issues.

Later phases are itemised when the phase before them ends; their themes are in [roadmap.md](roadmap.md).
