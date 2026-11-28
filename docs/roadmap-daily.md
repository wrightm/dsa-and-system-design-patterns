# Day-by-day plan: 30 November 2026 to 30 May 2027

Drafted by Claude on 2026-11-28. A draft until Michael confirms it. The overview and the later tracks are in [roadmap.md](roadmap.md).

- **Monday to Friday:** one hour a day in this repo. Michael writes the code and Claude walks him through it. Claude drafts each article from the week's `NOTES.md` outside the hour, and builds the animation from the recorded trace.
- **Saturday and Sunday:** about two and a half hours each day on the search platform, in its own repository. Michael writes the engine; Claude does scaffolding, harnesses, tests and review.
- **Feeder topic:** a weekday topic chosen because that month's platform work needs it, not because the course chapter raised it.
- **Catch-up weeks** (5, 12, 18 and 23) have no new chapter. If nothing is open, pull the next week forward.
- Every question asked during the hour goes into the topic's `NOTES.md` the same day.
- Chapter titles were read from the course pages on 2026-11-28. The problems inside each chapter were not visible, so the plan says "first problem" and "two more".

## Before week 1

- Give the go-ahead on pull request 1 (the new site), then the machine-learning module.
- Decide the items listed for Saturday 5 December, or tell Claude which are still blocked.

## Week 1: 30 Nov to 6 Dec 2026

Two pointers; dynamic array.

| Day | Work item |
|---|---|
| Mon 30 Nov | Coding patterns chapter 1, Two Pointers: read the chapter and solve the first problem. |
| Tue 1 Dec | Chapter 1: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 2 Dec | Topic: dynamic array. Scaffold with `scripts/new-topic.sh`. Write the version that fails: an array that grows by one slot per append, with a test counting the copies. |
| Thu 3 Dec | Dynamic array: doubling growth, insert and remove with shifting, bounds checks. Unit and property tests against `ArrayList`. |
| Fri 4 Dec | Record the append-with-resize scenario for the animation. Read `ArrayList.grow` at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 5 Dec | Platform: settle the open decisions: employer policy, licence, repository name and visibility, language for phases 0 and 1, the working agreement. |
| Sun 6 Dec | Platform: create the monorepo with its top-level layout, CI, the plan file and `decisions/`. Create the GitHub project with phase 0 broken into issues. |

## Week 2: 7 Dec to 13 Dec 2026

Hash maps and sets; open addressing.

| Day | Work item |
|---|---|
| Mon 7 Dec | Coding patterns chapter 2, Hash Maps And Sets: read the chapter and solve the first problem. |
| Tue 8 Dec | Chapter 2: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 9 Dec | Topic: open-addressing hash set. Write the version that fails: linear probing where remove just empties the slot, with a test that loses a key. |
| Thu 10 Dec | Open addressing: tombstones, load factor, resize. Property tests against `HashSet`. |
| Fri 11 Dec | JMH run against the chained hash map already published. Record a probe-sequence scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 12 Dec | Platform: read DDIA chapter 1. Write half a page of notes on which trade-offs the platform will have to make. |
| Sun 13 Dec | Platform: load generator, closed loop: N workers each sending a request and waiting, against a stub server. |

## Week 3: 14 Dec to 20 Dec 2026

Linked lists; LRU cache.

| Day | Work item |
|---|---|
| Mon 14 Dec | Coding patterns chapter 3, Linked Lists: read the chapter and solve the first problem. |
| Tue 15 Dec | Chapter 3: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 16 Dec | Topic: LRU cache. Write the version that fails: recency kept in a plain list, so every `get` scans it. Test counts the steps. |
| Thu 17 Dec | LRU cache from a hash map and a doubly linked list: constant-time `get`, `put` and eviction, with tests. |
| Fri 18 Dec | Read `LinkedHashMap` access order at a pinned JDK tag. Record an eviction scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 19 Dec | Platform: latency recording in the harness: a histogram reporting p50, p99 and p999. |
| Sun 20 Dec | Platform: open-loop mode: requests sent at a fixed arrival rate whether or not replies have come back. |

## Week 4: 21 Dec to 27 Dec 2026

Fast and slow pointers; cycle detection (holiday week).

| Day | Work item |
|---|---|
| Mon 21 Dec | Coding patterns chapter 4, Fast And Slow Pointers: read the chapter and solve the first problem. |
| Tue 22 Dec | Chapter 4: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 23 Dec | Topic: cycle detection. Failing version: a visited set that costs memory per node. Then Floyd's tortoise and hare, with tests. No article this week; notes only. |
| Thu 24 Dec | Off. Christmas Eve. |
| Fri 25 Dec | Off. Christmas Day. |
| Sat 26 Dec | Off. |
| Sun 27 Dec | Platform: read DDIA chapter 2. |

## Week 5: 28 Dec to 3 Jan 2027

Catch-up; percentiles and tail latency.

| Day | Work item |
|---|---|
| Mon 28 Dec | Catch-up: finish whichever of the dynamic array, hash set or LRU articles is still open. |
| Tue 29 Dec | Feeder topic for phase 0: percentiles. Write the version that fails: a mean that hides the tail, shown on a skewed sample. |
| Wed 30 Dec | Percentiles: a fixed-bucket latency histogram giving p50, p99 and p999. Tests against the exact answer from a sorted array. |
| Thu 31 Dec | Record a scenario of the histogram filling. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Fri 1 Jan | Off. New Year's Day. |
| Sat 2 Jan | Platform: overload experiment: run closed and open loop against a deliberately slow server. Run each twice and check p99 agrees within a few percent. |
| Sun 3 Jan | Platform: write decision record 001, load model: closed or open loop. |

## Week 6: 4 Jan to 10 Jan 2027

Sliding windows; ring buffer and monotonic deque.

| Day | Work item |
|---|---|
| Mon 4 Jan | Coding patterns chapter 5, Sliding Windows: read the chapter and solve the first problem. |
| Tue 5 Jan | Chapter 5: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 6 Jan | Topic: ring buffer and monotonic deque. Write the version that fails: recomputing the maximum of every window from scratch. Test counts comparisons. |
| Thu 7 Jan | Ring-buffer deque, then sliding-window maximum with a monotonic deque. Property tests against the naive version. |
| Fri 8 Jan | Read `ArrayDeque` at a pinned JDK tag. Record a window-slide scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 9 Jan | Platform: install Pyserini and run its MS MARCO passage BM25 baseline (about 8 GB of RAM, 15 GB of disk). Record the score. |
| Sun 10 Jan | Platform: read the BEIR reference models paper. Download two BEIR datasets and record size and download time. |

## Week 7: 11 Jan to 17 Jan 2027

Binary search; its invariants.

| Day | Work item |
|---|---|
| Mon 11 Jan | Coding patterns chapter 6, Binary Search: read the chapter and solve the first problem. |
| Tue 12 Jan | Chapter 6: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 13 Jan | Topic: binary search. Write the versions that fail: the midpoint that overflows and the loop that never ends, each pinned by a test. |
| Thu 14 Jan | Lower bound, upper bound and search-on-the-answer, each with its invariant written down. Property tests against a linear scan. |
| Fri 15 Jan | Read `Arrays.binarySearch` at a pinned JDK tag. Record a scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 16 Jan | Platform: relevance harness: load queries and judgements, compute recall and nDCG at 10. |
| Sun 17 Jan | Platform: reproduce the toolkit's BM25 score with your harness from its run file. Write decision record 002, test collection. |

## Week 8: 18 Jan to 24 Jan 2027

Stacks; monotonic stack.

| Day | Work item |
|---|---|
| Mon 18 Jan | Coding patterns chapter 7, Stacks: read the chapter and solve the first problem. |
| Tue 19 Jan | Chapter 7: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 20 Jan | Topic: monotonic stack. Write the version that fails: next-greater-element with two nested loops. Test counts comparisons. |
| Thu 21 Jan | Array-backed stack, then the monotonic stack solution. Property tests against the nested loops. |
| Fri 22 Jan | Record a scenario of the stack popping. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 23 Jan | Platform: clone Lucene, build it and run its tests, following the contributing guide. |
| Sun 24 Jan | Platform: set up luceneutil and complete one local benchmark run. No pull request yet. |

## Week 9: 25 Jan to 31 Jan 2027

Heaps; binary heap and top-k.

| Day | Work item |
|---|---|
| Mon 25 Jan | Coding patterns chapter 8, Heaps: read the chapter and solve the first problem. |
| Tue 26 Jan | Chapter 8: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 27 Jan | Topic: binary heap. Write the version that fails: top-k by sorting everything. JMH run to record the cost. |
| Thu 28 Jan | Array heap: sift up, sift down, heapify, and a bounded heap for top-k. Property tests against sorting. |
| Fri 29 Jan | Read `PriorityQueue.siftDown` at a pinned JDK tag. Record a sift-down scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 30 Jan | Platform: publish on this site: the project introduction and decision records 001 and 002 (Claude wires the new section). Set up the RSS feed and email list. |
| Sun 31 Jan | Platform: phase 0 retrospective. Tick the phase 0 checklist. Approve or edit the LinkedIn introduction draft. Break phase 1 into issues. |

## Week 10: 1 Feb to 7 Feb 2027

Intervals; skip list.

| Day | Work item |
|---|---|
| Mon 1 Feb | Coding patterns chapter 9, Intervals: read the chapter and solve the first problem. |
| Tue 2 Feb | Chapter 9: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 3 Feb | Feeder topic for phase 1: skip list (the memtable). Write the version that fails: a sorted linked list where insert walks every node. |
| Thu 4 Feb | Skip list with seeded random levels, ordered iteration. Property tests against `TreeMap`. |
| Fri 5 Feb | Record an insert scenario. Note how `ConcurrentSkipListMap` differs under Loose ends. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 6 Feb | Platform (phase 1): read the FoundationDB summary's simulation section and start DDIA chapter 4. |
| Sun 7 Feb | Platform: the simulation layer first: interfaces for clock, disk and network, driven by one seeded scheduler. |

## Week 11: 8 Feb to 14 Feb 2027

Prefix sums; Fenwick tree.

| Day | Work item |
|---|---|
| Mon 8 Feb | Coding patterns chapter 10, Prefix Sums: read the chapter and solve the first problem. |
| Tue 9 Feb | Chapter 10: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 10 Feb | Topic: Fenwick tree. Write the version that fails: a prefix-sum array that must be rebuilt on every update. |
| Thu 11 Feb | Fenwick tree: point update and range query. Property tests against the naive array. |
| Fri 12 Feb | Record an update scenario showing which cells change. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 13 Feb | Platform: write-ahead log: a versioned record format, append and sync through the disk interface. |
| Sun 14 Feb | Platform: recovery by replaying the log. A simulated kill during writes, replayed from its seed. |

## Week 12: 15 Feb to 21 Feb 2027

Catch-up; bloom filter.

| Day | Work item |
|---|---|
| Mon 15 Feb | Catch-up: finish any open article from the last five weeks. |
| Tue 16 Feb | Feeder topic for phase 1: bloom filter. Write the version that fails: an exact set, with its memory per key measured. |
| Wed 17 Feb | Bloom filter with k hash functions by double hashing. Test the false-positive rate against the formula. |
| Thu 18 Feb | JMH run and a scenario of bits being set. |
| Fri 19 Feb | Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. Quarterly check: articles published against this plan. |
| Sat 20 Feb | Platform: memtable (a skip list) with put, get and delete markers. |
| Sun 21 Feb | Platform: flush the memtable to a sorted file with a block index. |

## Week 13: 22 Feb to 28 Feb 2027

Trees; binary search tree and AVL balancing.

| Day | Work item |
|---|---|
| Mon 22 Feb | Coding patterns chapter 11, Trees: read the chapter and solve the first problem. |
| Tue 23 Feb | Chapter 11: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 24 Feb | Topic: balanced search tree. Write the version that fails: a plain binary search tree fed sorted input, with a test showing its height equals its size. |
| Thu 25 Feb | AVL insert with rotations. Property test on the height invariant and against `TreeMap`. |
| Fri 26 Feb | Record a rotation scenario. Read how `TreeMap` rebalances (red-black) at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 27 Feb | Platform: read path across the memtable and sorted files, newest first, with a bloom filter per file. |
| Sun 28 Feb | Platform: read the LSM-tree paper and the first week of Mini-LSM. Note where your design differs. |

## Week 14: 1 Mar to 7 Mar 2027

Tries.

| Day | Work item |
|---|---|
| Mon 1 Mar | Coding patterns chapter 12, Tries: read the chapter and solve the first problem. |
| Tue 2 Mar | Chapter 12: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 3 Mar | Topic: trie. Write the version that fails: prefix search over a hash set, which has to scan every key. |
| Thu 4 Mar | Trie: insert, search and prefix iteration, with tests. |
| Fri 5 Mar | Measure memory for array children against map children. Record an insert scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 6 Mar | Platform: leveled compaction. |
| Sun 7 Mar | Platform: tiered compaction behind the same interface. |

## Week 15: 8 Mar to 14 Mar 2027

Graphs; representations and traversal.

| Day | Work item |
|---|---|
| Mon 8 Mar | Coding patterns chapter 13, Graphs: read the chapter and solve the first problem. |
| Tue 9 Mar | Chapter 13: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 10 Mar | Topic: graph traversal. Write the versions that fail: an adjacency matrix on a sparse graph (memory), and recursive depth-first search on a long path (stack overflow). |
| Thu 11 Mar | Adjacency list, iterative breadth-first and depth-first search, topological sort. Tests. |
| Fri 12 Mar | Record a breadth-first scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 13 Mar | Platform: measure write, read and space amplification for both compaction strategies. |
| Sun 14 Mar | Platform: write decision record 003, compaction: leveled or tiered. |

## Week 16: 15 Mar to 21 Mar 2027

Backtracking; B-tree.

| Day | Work item |
|---|---|
| Mon 15 Mar | Coding patterns chapter 14, Backtracking: read the chapter and solve the first problem. |
| Tue 16 Mar | Chapter 14: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 17 Mar | Feeder topic for phase 1: B-tree. Write the version that fails: a binary tree stored on disk, with a test counting one page read per level. |
| Thu 18 Mar | B-tree: search and insert with node splits. Property tests on the invariants. Delete is left for the catch-up week. |
| Fri 19 Mar | Record a node-split scenario. Start the article notes; this one takes two weeks. |
| Sat 20 Mar | Platform: a B-tree store behind the same interface as the LSM engine (an existing library is allowed here). |
| Sun 21 Mar | Platform: measure write throughput, read latency and space for both. Write decision record 004, storage structure. |

## Week 17: 22 Mar to 28 Mar 2027

Dynamic programming; edit distance.

| Day | Work item |
|---|---|
| Mon 22 Mar | Coding patterns chapter 15, Dynamic Programming: read the chapter and solve the first problem. |
| Tue 23 Mar | Chapter 15: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 24 Mar | Topic: edit distance. Write the version that fails: plain recursion, with a test counting the calls. |
| Thu 25 Mar | Memoised, tabulated and two-row versions. Property test that all three agree. |
| Fri 26 Mar | Record the table filling in. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 27 Mar | Platform (Easter weekend, light): read DDIA chapter 5. |
| Sun 28 Mar | Off. Easter Sunday. |

## Week 18: 29 Mar to 4 Apr 2027

Catch-up (Easter week).

| Day | Work item |
|---|---|
| Mon 29 Mar | Off. Easter Monday. |
| Tue 30 Mar | Catch-up: B-tree delete with merge and borrow, with tests. |
| Wed 31 Mar | Catch-up: finish the B-tree article with Claude's draft. |
| Thu 1 Apr | Catch-up: finish any other open article. |
| Fri 2 Apr | Review the first four months: which chapters produced articles, which did not, and why. Adjust the weekday rhythm if needed. |
| Sat 3 Apr | Platform: change the log and segment formats and still read the old files. |
| Sun 4 Apr | Platform: the phase 1 crash test: kill during writes, no acknowledged data lost, replay exact from the seed. |

## Week 19: 5 Apr to 11 Apr 2027

Greedy; inverted index.

| Day | Work item |
|---|---|
| Mon 5 Apr | Coding patterns chapter 16, Greedy: read the chapter and solve the first problem. |
| Tue 6 Apr | Chapter 16: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 7 Apr | Feeder topic for phase 1: inverted index. Write the version that fails: scanning every document for every query. |
| Thu 8 Apr | Tokenise, build posting lists, answer AND queries by merging sorted lists. Tests. |
| Fri 9 Apr | Record an intersection scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 10 Apr | Platform: read DDIA chapter 3. Analyser and an in-memory inverted index in the engine. |
| Sun 11 Apr | Platform: write the index as an immutable segment with variable-byte posting lists. |

## Week 20: 12 Apr to 18 Apr 2027

Sort and search; merge sort and k-way merge.

| Day | Work item |
|---|---|
| Mon 12 Apr | Coding patterns chapter 17, Sort And Search: read the chapter and solve the first problem. |
| Tue 13 Apr | Chapter 17: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 14 Apr | Topic: k-way merge. Write the version that fails: joining k sorted runs and sorting the lot again. |
| Thu 15 Apr | Merge sort, then k-way merge using the heap from the heaps week. Property tests. |
| Fri 16 Apr | Record a merge scenario. Put what you did not verify about TimSort under Loose ends. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 17 Apr | Platform: BM25 scoring by scoring every matching document. |
| Sun 18 Apr | Platform: check your ranking against the phase 0 baseline with the relevance harness. |

## Week 21: 19 Apr to 25 Apr 2027

Bit manipulation; variable-byte encoding and bitsets.

| Day | Work item |
|---|---|
| Mon 19 Apr | Coding patterns chapter 18, Bit Manipulation: read the chapter and solve the first problem. |
| Tue 20 Apr | Chapter 18: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 21 Apr | Feeder topic for phase 1: posting compression. Write the version that fails: postings as four-byte integers, with index size measured. |
| Thu 22 Apr | Delta plus variable-byte encode and decode, and a bitset. Round-trip property tests. |
| Fri 23 Apr | JMH run of decode speed. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 24 Apr | Platform: PForDelta-style and bitmap posting compression behind the same interface. |
| Sun 25 Apr | Platform: measure index size and decode speed. Write decision record 005, posting compression. |

## Week 22: 26 Apr to 2 May 2027

Maths and geometry; BM25.

| Day | Work item |
|---|---|
| Mon 26 Apr | Coding patterns chapter 19, Math And Geometry: read the chapter and solve the first problem. |
| Tue 27 Apr | Chapter 19: solve two more problems. Commit all three to `challenges/` with a line on why the pattern fits each. |
| Wed 28 Apr | Feeder topic for phase 1: BM25. Write the version that fails: raw term frequency, with a tiny corpus where the longest document always wins. |
| Thu 29 Apr | TF-IDF, then BM25 with k1 and b. Tests on scores worked out by hand. |
| Fri 30 Apr | Check the formula against Lucene's `BM25Similarity` at a pinned tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 1 May | Platform: read the Block-Max WAND paper and the paper on how it reached Lucene. |
| Sun 2 May | Platform: WAND top-k evaluation. |

## Week 23: 3 May to 9 May 2027

Catch-up; WAND.

| Day | Work item |
|---|---|
| Mon 3 May | Catch-up: finish any open article. |
| Tue 4 May | Feeder topic for phase 1: WAND. Write the version that fails: scoring every match, with a test counting documents scored. |
| Wed 5 May | WAND with per-term maximum scores. Property test: same top-k as the exhaustive version. |
| Thu 6 May | Record a scenario showing documents being skipped. |
| Fri 7 May | Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. Write a short retrospective on the coding patterns course. |
| Sat 8 May | Platform: Block-Max WAND. |
| Sun 9 May | Platform: measure query latency at k of 10 and 1,000 for all three. Write decision record 006, top-k evaluation. |

## Week 24: 10 May to 16 May 2027

OO design chapters 1 to 3; interfaces over type switches.

| Day | Work item |
|---|---|
| Mon 10 May | OO design chapters 1 and 2: what the interview is and the framework. |
| Tue 11 May | OO design chapter 3, OOP Fundamentals. |
| Wed 12 May | Topic: polymorphism. Write the version that fails: a `switch` on type that silently misses a newly added type, pinned by a test. |
| Thu 13 May | An interface with one implementation per type, and a sealed hierarchy so the compiler catches a missing case. Tests. |
| Fri 14 May | Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 15 May | Platform: phrase queries and filter queries. |
| Sun 16 May | Platform: a small query language parsed and compiled to an execution plan. |

## Week 25: 17 May to 23 May 2027

OO design chapter 4, parking lot; strategy pattern.

| Day | Work item |
|---|---|
| Mon 17 May | OO design chapter 4, Design a Parking Lot: write your own requirements and class diagram before reading the solution. |
| Tue 18 May | Parking lot: implement your design in `oo-design/` with tests. |
| Wed 19 May | Topic: strategy pattern. Write the version that fails: pricing as an if/else chain that every new rule has to edit. |
| Thu 20 May | Pricing as strategies chosen at run time. Tests per rule. |
| Fri 21 May | Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. |
| Sat 22 May | Platform: find and prepare your first Lucene pull request: a test, a documentation fix or a luceneutil task. |
| Sun 23 May | Platform: open the pull request. Note the date for a friendly reminder if there is no reply. |

## Week 26: 24 May to 30 May 2027

OO design chapter 5, movie ticket booking; month-6 checkpoint.

| Day | Work item |
|---|---|
| Mon 24 May | OO design chapter 5, Design a Movie Ticket Booking System: your own requirements and class diagram first. |
| Tue 25 May | Ticket booking: implement your design in `oo-design/` with tests. |
| Wed 26 May | Topic: double booking. Write the version that fails: two threads reserve the same seat, reproduced by a test. |
| Thu 27 May | Fix it with a lock, then with compare-and-set. A concurrency test for each. |
| Fri 28 May | Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass. Count the weekday hours actually spent since December. |
| Sat 29 May | Platform: tick the phase 1 checklist and write the phase 1 retrospective. |
| Sun 30 May | Month-6 checkpoint for both tracks: real hours against plan, rescale the dates, then write the next day-by-day plan (June to November 2027) and break phase 2 into issues. |
