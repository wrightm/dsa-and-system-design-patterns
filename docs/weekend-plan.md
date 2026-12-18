# Weekend plan

Drafted by Claude on 2026-11-28 from Michael's answers and from research done the same day. The overview is in [roadmap.md](roadmap.md).

Saturday and Sunday, four hours in all, search and nothing else. Monday to Friday have their own plan, [weekday-plan.md](weekday-plan.md).

## The aim

In Michael's words: "to be a search world class expert and be a lead maintainer on Lucene and OpenSearch and build my own plugins."

The plan works upstream first. The main output is merged pull requests in Apache Lucene and OpenSearch, and later plugins of his own. Learning is in service of that: a crash course to get the architecture at a high level, then each topic studied in depth when a problem needs it.

Areas, in his order: vectors and hybrid search, distributed search, then AI search, personalisation and learning to rank.

## How the list works

- **One ordered list (`P`) and no dates.** One item is about two hours, so a weekend takes two. A missed weekend is just a missed weekend.
- **Marking an item done:** tick it and add the date, like `- [x] P001 ... (done 2026-12-05)`. `python3 scripts/progress.py` reads those dates and reports the pace and where it leads.
- **Five kinds of item.** *Study* ends with notes in his own words. *Contribute* ends with a pull request opened, or a comment or benchmark posted on an issue. *Build* is a small, simplified version of part of a real engine, written from scratch in [`search/`](../search/README.md), to give him a grounding in the idea before or while he works on the real code. *Review* ends with his comment on someone else's open pull request; the rules are under [Reviewing](#reviewing). *Article* is for a build large enough that its write-up needs a sitting of its own, and ends with the article published.
- **A build carries its article.** A Build item that names an article is done when the article is published. If that takes a second sitting, the item stays unticked until then, and the pace `progress.py` reports will show it.
- **Issues go stale.** Every issue number below was open with no pull request against it on 28 November 2026. Before starting one, check it is still open and unclaimed, and comment on it before writing code. If it has gone, take another from the same area and edit the item.
- **Where things go.** Notes go in [`search/notes/`](../search/notes/README.md), one file per project, and one per pull request reviewed in [`reviews/`](../search/notes/reviews/README.md). Build items and articles are topics in `search/`, listed in the [search catalogue](../topics/search.md). He can take a Build topic from the catalogue at any point; add it to the list as an item when he does. A build that covers two catalogue entries is one topic folder and one article; both entries are ticked and linked to it.
- **Depth before a change or a review.** Decided by Michael on 2026-11-29: to contribute to an area or review in it he needs deep knowledge of the topic it draws on, and that takes reading the real code, a small build of his own and an article on the topic and the build. A topic that is only read (a tokeniser he does not change, say) is the exception, and the item says so.
- Stages 0 to 2 are itemised. Each later stage is itemised when the one before it ends.

## Rules for working upstream

These come from the projects' own policies, read on 28 November 2026. Re-read them before the first pull request to each project.

| | Apache Lucene | OpenSearch |
|---|---|---|
| AI policy | [AI_POLICY.md](https://github.com/apache/lucene/blob/main/AI_POLICY.md): AI is allowed as a coding tool; he must explain every change in his own words; AI must not write comments to maintainers; pull requests made by autonomous agents are closed | [AI usage policy](https://github.com/opensearch-project/.github/blob/main/CONTRIBUTING.md#ai-usage-policy): substantial AI use must be disclosed with the tool named; he must understand the change and answer questions on it |
| Sign-off | None; a CHANGES entry may be asked for | `Signed-off-by` with his real name on every commit (DCO) |
| Where | Pull requests against `main` of [apache/lucene](https://github.com/apache/lucene); needs JDK 25 | One repository per plugin under [opensearch-project](https://github.com/opensearch-project); core needs JDK 21 or later |
| Evidence | Performance changes come with [luceneutil](https://github.com/mikemccand/luceneutil) numbers | `k-NN` and `neural-search` fail a pull request with no CHANGELOG entry |

One rule covers both, agreed with Michael on 2026-11-28:

- **Michael writes everything that goes upstream:** the code, the tests, the pull request description, and every comment and reply.
- **Claude explains code, helps find and size issues, and reviews his work locally.** Claude never writes text that is posted upstream and never opens a pull request.
- If Claude's help with a change was substantial, he says so in the pull request, naming the tool, wherever the project asks for it.

## Reviewing

Decided by Michael on 2026-11-29.

- **A review is an item of its own**, so it has two hours and is not squeezed out.
- **He reviews inside topics he has built.** After stage 1 that is HNSW, rank fusion and hybrid scoring, and text chunking; each build adds to it. A pull request on a topic he has not built is left alone, or becomes the reason for the next Build item. If it merges first, he can still review it locally as practice.
- **Notes before a comment.** Each review gets a file in `search/notes/reviews/` that says what the change does, what it could break (index format, performance, concurrency, the public API), which topic it draws on, and what he ran.
- **He writes the comment.** Claude can question him on the change and check his reading against the code. Claude writes none of what is posted.
- **One item in four**, agreed by Michael on 2026-11-29: of the items from the first Build item on, at least one in four is a Review. That holds whenever the list changes: an item added, repeated or swapped is checked against it, and each later stage is itemised with its reviews. `python3 scripts/check-docs.py` fails when the list falls short.

## Where this meets the weekday plan

Weekdays build the general data structures in this repo. At the weekend the same structures turn up inside a production search engine. Before a *Build* item, check whether the weekday plan has already built the structure, and reuse it.

| Weekend work | What the weekday plan gives it |
|---|---|
| Top-k collection; candidate queues in HNSW | Binary heap and quickselect (weekday learning A8, A17) |
| Posting lists and skipping | Binary search (A6); skip list (weekday stage C) |
| Live documents, filters, filtered vector search | Bit set (A18) |
| Term dictionary, suggesters | Trie (A12) |
| HNSW graph search | Graph traversal (A13) |
| Segment merging | Merge sort (A17) |
| Shards, replicas, routing | Consistent hashing and quorums (weekday stage C) |
| Translog, pull-based ingestion | Append-only log (weekday stage C) |

Search topics are not added to the weekday lists. If a weekend item needs a structure the weekdays have not reached, study it here and tick nothing on the weekday list: the weekday item later links to these notes. In the other direction, the weekday system design chapters on search (autocomplete, email search, the web crawler) are a chance to explain weekend work at interview level.

## Stage 0: crash course and set-up

High level only. The point is a map of both systems, good enough to know where an issue lives. Passed when he can draw, from memory, the path of a document into an index and the path of a query back out, in Lucene and in an OpenSearch cluster.

What to read for P001 to P005 and P010, in order, is in the [Lucene reading list](../search/notes/lucene-reading.md).

- [x] P001 Set up Lucene: JDK 25, fork and clone `apache/lucene`, run `./gradlew check`, then one test class on its own. Subscribe to the `dev@lucene.apache.org` list. (done 2026-12-12)
- [ ] P002 Study: what a search engine does, end to end. Document, analysis, inverted index, query, scoring, top k. Index a folder of text files with Lucene's demo module and search it. One page of notes.
- [ ] P003 Study: how Lucene stores an index. The index writer, segments, flush, commit, merge, readers and codecs. Open the index from P002 in Luke and name what each file holds.
- [ ] P004 Study: how Lucene answers a query. From a query to a scorer to a collector, and where BM25 comes in. Step through one term query in the debugger.
- [ ] P005 Study: vectors in Lucene. Index ten thousand vectors, run a nearest-neighbour query, and find where the HNSW graph and the quantised vectors live on disk.
- [ ] P006 Set up OpenSearch: fork and clone `opensearch-project/OpenSearch`, `./gradlew assemble`, `./gradlew run`, then index and search some documents over REST.
- [ ] P007 Study: OpenSearch's architecture. Cluster, nodes, index, shards and replicas; how a shard is a Lucene index; cluster state, translog, refresh and flush.
- [ ] P008 Study: the path of one search request. Coordinating node, query phase, fetch phase, reduce. Follow one request through the code with the debugger or logs.
- [ ] P009 Study: plugins. Install `k-NN` and `neural-search` on the local cluster, run a vector query and a hybrid query through a search pipeline, and note which plugin does what.
- [ ] P010 Study: how the two projects are run. Lucene: the Apache way, committers, the project management committee, the dev list, releases. OpenSearch: the steering committee, maintainers per repository, the contribution ladder, the release train. Re-read both AI policies and both contributing guides.
- [ ] P011 Set up luceneutil and its vector benchmark (`knnPerfTest.py`). Run it twice and check the two results agree within a few percent.
- [ ] P012 Write up the crash course as an article on this site: one map of Lucene and one of OpenSearch, with the two paths drawn. Run `python3 scripts/progress.py`.

## Stage 1: first merges

Small, well-specified changes, to learn each project's process. Each one is preceded by the topic it turns on: read in the real code, built small in `search/`, and written up; the items that are read only say why. Passed when three pull requests are merged, at least one in each project.

- [ ] P013 Study: HNSW in depth. The paper, then Lucene's implementation under `org.apache.lucene.util.hnsw`: how a search walks the layers, and how a node is inserted.
- [ ] P014 Build: a minimal HNSW in `search/`, in memory, insert and search only, measured for recall against a brute-force scan. It reuses the weekday heap if that exists.
- [ ] P015 Article: HNSW. Record a search or an insert from his implementation for the animation. Read Claude's article draft against his notes, correct it, and publish if the gates pass.
- [ ] P016 Review: one open pull request in Lucene on HNSW search (the graph walk, the candidate queue, early exit), read against his own build before he opens a pull request of his own. Notes first, in `search/notes/reviews/`, then his own comment.
- [ ] P017 Study for Lucene [#17081](https://github.com/apache/lucene/issues/17081): how HNSW graphs are merged when segments merge, and what `M` controls. Comment on the issue. Merging is read only: it is Lucene's own, and his HNSW from P014 gives him `M` and the graph.
- [ ] P018 Contribute: the regression test #17081 asks for, HNSW merges across segments with different `M`. Open the pull request.
- [ ] P019 Review: one open pull request in Lucene on building the HNSW graph (insertion, choosing neighbours, `M` and `beamWidth`). A pull request on merging graphs waits until he has built a merge in stage 2. Notes first, in `search/notes/reviews/`, then his own comment.
- [ ] P020 Build: rank fusion in `search/`. Reciprocal rank fusion, and score normalisation (min-max, L2) with combination (arithmetic, geometric and harmonic mean), with tests for tied scores and for a result missing from one list. Read Claude's article draft against his notes, correct it, and publish if the gates pass. It serves P021 if he takes #14769, and P023 either way. One topic and one article for two catalogue entries: reciprocal rank fusion, and score normalisation and combination.
- [ ] P021 Study and contribute, one of: Lucene [#16793](https://github.com/apache/lucene/issues/16793), a flaky late-interaction test diagnosed as a one-ulp difference; or [#14769](https://github.com/apache/lucene/issues/14769), documenting what reciprocal rank fusion does with tied scores. The #16793 option is read only: the fix is a tolerance in a test, and late interaction is not built here.
- [ ] P022 Contribute: finish and open the pull request from P021. Answer review on P018.
- [ ] P023 Set up `neural-search`: build it, run its tests, set up commit sign-off. Study: how a hybrid query runs and where scores are normalised and combined.
- [ ] P024 Review: one open pull request on rank fusion or hybrid scoring, in Lucene or `neural-search`. Notes first, in `search/notes/reviews/`, then his own comment.
- [ ] P025 Build: a text chunker in `search/` that splits by code point, so a surrogate pair is never cut. Write the version that splits by `char` first and pin the failure with a test. Read Claude's article draft against his notes, correct it, and publish if the gates pass.
- [ ] P026 Contribute: neural-search [#2060](https://github.com/opensearch-project/neural-search/issues/2060), the text chunker splits surrogate pairs.
- [ ] P027 Contribute, one of: neural-search [#2063](https://github.com/opensearch-project/neural-search/issues/2063), CJK tokenisers in `fixed_token_length`; or [#979](https://github.com/opensearch-project/neural-search/issues/979), decoupling `HybridQueryBuilderTests` from k-NN types. Read only either way: #2063 is a tokeniser he reads, and #979 is test plumbing.
- [ ] P028 Review: one open pull request in `neural-search` on text chunking or hybrid scoring. Notes first, in `search/notes/reviews/`, then his own comment.
- [ ] P029 Answer review on every open pull request until three are merged. Repeat this item if needed.
- [ ] P030 Write up: what the first merged change in each project taught, as an article. Run `python3 scripts/progress.py`.

## Stage 2: vectors

His first area. Each topic is read in the real code, built small in `search/` and written up before the change that needs it; the items that are read only say why. Passed when a change is merged that needed a benchmark to justify it.

- [ ] P031 Build: add a similarity-threshold search to his HNSW from P014, returning every vector within a given similarity instead of the top k, with a test against a brute-force scan. Add it to the HNSW article as a section.
- [ ] P032 Study for Lucene [#15869](https://github.com/apache/lucene/issues/15869), short-circuiting HNSW for similarity-based vector queries: read the nearest-neighbour path it mirrors. Comment on the issue with the approach.
- [ ] P033 Contribute: #15869, with luceneutil numbers before and after.
- [ ] P034 Review: one open HNSW pull request in Lucene, with numbers. Run luceneutil against it and post the result with his reading of the change. Notes first, in `search/notes/reviews/`, then his own comment.
- [ ] P035 Study: scalar quantisation. What is lost, what is re-scored, and how Lucene's quantised vector formats store it.
- [ ] P036 Build: scalar quantisation in `search/`. Quantise floats to bytes, measure the recall lost against exact search, and win it back by re-scoring. Read Claude's article draft against his notes, correct it, and publish if the gates pass.
- [ ] P037 Build: write-once segments of vectors in `search/`, each with a checksum footer, and a merge of several into one. Read Claude's article draft against his notes, correct it, and publish if the gates pass. It serves either issue in P039. One topic and one article for two catalogue entries: segments, and segment merging.
- [ ] P038 Review: one open pull request in Lucene on scalar quantisation. Notes first, in `search/notes/reviews/`, then his own comment.
- [ ] P039 Study and contribute, one of: Lucene [#16850](https://github.com/apache/lucene/issues/16850), avoiding the separate integrity read of `.vec` on merge; or [#16903](https://github.com/apache/lucene/issues/16903), random reads in asymmetric-quantisation merges.
- [ ] P040 Contribute: finish P039 with benchmark evidence and open the pull request.
- [ ] P041 Review: one open pull request in Lucene on merging segments or vector files. Notes first, in `search/notes/reviews/`, then his own comment.
- [ ] P042 Contribute: one open `KnnGraphTester` issue in luceneutil ([#644](https://github.com/mikemccand/luceneutil/issues/644), [#645](https://github.com/mikemccand/luceneutil/issues/645), [#625](https://github.com/mikemccand/luceneutil/issues/625) or [#609](https://github.com/mikemccand/luceneutil/issues/609)). Read only: the tool measures recall, which his HNSW build in P014 already does.
- [ ] P043 Set up `k-NN`: build the Java and native parts, run it on the local cluster. Study: how a vector field is mapped to an engine (`faiss` or `lucene`) and where native memory is held.
- [ ] P044 Review: one open pull request in `k-NN` on the `lucene` engine, where the HNSW is the one he has built. The `faiss` engine waits until he has read FAISS. Notes first, in `search/notes/reviews/`, then his own comment.
- [ ] P045 Contribute: k-NN [#3599](https://github.com/opensearch-project/k-NN/issues/3599), model search exposes the internal index. Read only: plugin plumbing with no structure of its own to build.
- [ ] P046 Contribute: k-NN [#3636](https://github.com/opensearch-project/k-NN/issues/3636), derived source returns a placeholder for a parent-path `_source` include. Read only, for the same reason.
- [ ] P047 Review: one open pull request in `k-NN` on scalar quantisation, which he has built. Product and binary quantisation are left alone here. Notes first, in `search/notes/reviews/`, then his own comment.
- [ ] P048 Study: product quantisation and inverted-file indexes, read in FAISS. Build FAISS from source and run its tests.
- [ ] P049 Build: k-means and product quantisation in `search/`. Train codebooks, encode, search with distance tables, and measure recall against exact search. One topic for two catalogue entries: k-means, and product quantisation.
- [ ] P050 Article: product quantisation. Record an encode from his implementation for the animation. Read Claude's article draft against his notes, correct it, and publish if the gates pass.
- [ ] P051 Review: one open pull request in `k-NN` on product quantisation or the `faiss` engine's encoders. Notes first, in `search/notes/reviews/`, then his own comment.
- [ ] P052 Contribute: k-NN [#3566](https://github.com/opensearch-project/k-NN/issues/3566), measuring whether fp16 encode and decode can be skipped in FAISS. Benchmark work that leads into FAISS itself. It sits on the scalar quantisation built in P036.
- [ ] P053 Contribute: a first FAISS change that the k-NN work turned up. It needs Meta's contributor licence agreement. It sits on the product quantisation built in P049.
- [ ] P054 Review: one open pull request in Lucene, `k-NN` or `neural-search`, inside any topic he has built so far. Notes first, in `search/notes/reviews/`, then his own comment.
- [ ] P055 Study: filtered vector search. How Lucene applies a filter during the graph walk, and what [#16586](https://github.com/apache/lucene/issues/16586) proposes.
- [ ] P056 Build: filtered vector search in `search/`, on his HNSW with a bit set of allowed documents. Compare filtering during the walk with filtering afterwards, for recall and for nodes visited. It reuses the weekday bit set if that exists. Read Claude's article draft against his notes, correct it, and publish if the gates pass.
- [ ] P057 Contribute: pick one separable part of Lucene #16586 and comment on it with a proposal.
- [ ] P058 Review: one open pull request on filtered vector search, in Lucene or `k-NN`. Notes first, in `search/notes/reviews/`, then his own comment.
- [ ] P059 Write up the stage: one article on what he changed and measured. Run `python3 scripts/progress.py`, and itemise stage 3, with one review in four.

## Later stages, in outline

| Stage | Focus | Passed when |
|---|---|---|
| 3. Hybrid and distributed search | Hybrid and rerank pipelines in `neural-search`. In OpenSearch core: replication, the remote store, how a search fans out. A first core pull request. His first plugin, started from the [plugin template](https://github.com/opensearch-project/opensearch-plugin-template-java). | His plugin runs on a released OpenSearch, and one core change is merged |
| 4. AI search, ranking, personalisation | Agentic search and summaries (`neural-search`, `ml-commons`), learning to rank (`opensearch-learning-to-rank-base`), relevance tooling (`search-relevance`), behaviour data (`user-behavior-insights`) | Set when stage 3 ends |
| 5. Towards maintainer | Owning an area: design proposals, reviewing as much as writing, testing release candidates, answering on the lists and forums | See below |

Machine learning and generative AI courses are read here a chapter at a time, when a stage needs them: embeddings and retrieval evaluation in stage 2, learning to rank and language models in stage 4.

## What "maintainer" means in each project

Neither title can be applied for, so the plan tracks what he controls: pull requests merged, reviews given, benchmarks posted, and how long he has kept it up.

- **Lucene.** Committers are invited by the project management committee. No written Lucene-specific criteria were found. The Apache guidance counts design, documentation, testing, reviewing, list participation and release-candidate testing as well as code. Two committers were welcomed in November 2026, one after sustained work on one vector feature.
- **OpenSearch.** The [contribution ladder](https://github.com/opensearch-project/technical-steering/blob/main/policies/CONTRIBUTION_LADDER.md) goes from the public to member (sponsored by one maintainer) to maintainer. A maintainer is nominated by an existing one and needs three votes in favour and no veto over a week. Maintainers are per repository, so a small repository such as `neural-search` or the learning-to-rank plugin is the realistic first place.

Expect years, not months, at four hours a weekend.

## Other projects

From the research on 2026-11-28. Outside-contributor shares were estimates.

| Project | Decision | Why |
|---|---|---|
| FAISS | Contribute, through `k-NN` (stage 2) | It is OpenSearch's default vector engine, so a change counts in both |
| JVector, through `opensearch-jvector` | Optional, after stage 2 | Java, on-disk graph indexes, a small plugin |
| Vespa | Read only | Strong on tensor ranking and real-time updates; almost all merges are from staff |
| DiskANN, Lance | Read only | Good reading; neither feeds Lucene or OpenSearch |
| Tantivy, hnswlib, USearch, cuVS | Leave | Repeats Lucene, near-dormant, low signal, and needs a GPU, in that order |
