# Lucene reading list

Put together by Claude on 2026-12-06 at Michael's request, for stage 0 of the [weekend plan](../../docs/weekend-plan.md). It is a list of what to read, not notes: his notes go in `lucene.md` beside this file, in his words.

What was checked, and what was not:

- Every source file below exists at the tag `releases/lucene/10.6.0` (released 29 October 2026, the latest on the day), and the line counts are from that tag. In his clone the same paths are under `~/projects/lucene`.
- Every web link answered on 2026-12-06, except the one listed under "Not checked" at the end.
- The Javadoc links go to 10.5.2. The 10.6.0 Javadoc pages were not on the site on the day (the folder was there without them). Both releases use the same codec, `lucene104`.
- Every description was checked against the thing it describes on 2026-12-06: the source files and in-repo guides at the tag, the articles and pages by reading them. The first version of this list described the articles from memory, and the check corrected eight entries.
- The articles are old: the dates are given beside each. They are here for the ideas. Class names, defaults and APIs in them have changed, so trust the code at the tag over the article.

The order follows the plan's Study items. Each part is about one sitting of reading, before the hands-on work the item asks for.

## 1. The project and how to build it (P001)

| Read | Why |
|---|---|
| [`README.md`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/README.md), [`CONTRIBUTING.md`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/CONTRIBUTING.md) | How to build, and how a change gets in |
| [`AI_POLICY.md`](https://github.com/apache/lucene/blob/main/AI_POLICY.md) | The rules on AI assistance. On `main` only: it was added in September 2026 and is not in the 10.6.0 tag |
| [`help/workflow.md`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/help/workflow.md), [`help/tests.md`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/help/tests.md) | The Gradle tasks used day to day, and how to run one test and repeat a failure with its seed |
| [`help/IDEs.md`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/help/IDEs.md) | Opening the project in an IDE |
| [Lucene Core home](https://lucene.apache.org/core/), [features](https://lucene.apache.org/core/features.html) | What the library says it is |
| [Developer resources](https://lucene.apache.org/core/developer.html) | Where the source, the nightly builds and the nightly benchmarks are |
| [Mailing lists](https://lucene.apache.org/core/discussion.html) | The lists and how to subscribe; the `dev` list subscription for P001 is here |

## 2. What a search engine does, end to end (P002)

| Read | Why |
|---|---|
| [Core module overview](https://lucene.apache.org/core/10_5_2/core/index.html) | The front page of the core Javadoc: a short indexing and searching example, and the packages named in one place |
| [Demo module overview](https://lucene.apache.org/core/10_5_2/demo/index.html) | A walk through indexing a folder of text files and searching it, which is the exercise P002 asks for |
| [`IndexFiles.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/demo/src/java/org/apache/lucene/demo/IndexFiles.java) (289 lines) and `SearchFiles.java` (322 lines) | The two programs that walk-through describes. Read them whole |
| [`analysis` package guide](https://lucene.apache.org/core/10_5_2/core/org/apache/lucene/analysis/package-summary.html) | Parsing against tokenising against analysis, and why index-time and search-time analysis must agree. Read as far as "Indexing Analysis vs. Search Analysis" |
| [Classic query parser syntax](https://lucene.apache.org/core/10_5_2/queryparser/org/apache/lucene/queryparser/classic/package-summary.html) | The query language `SearchFiles` accepts at its prompt: it parses each line with this `QueryParser` |
| [Elasticsearch from the Bottom Up, Part 1](https://www.elastic.co/blog/found-elasticsearch-from-the-bottom-up) (2013) | Starts from the inverted index, then how indexes are built, then segments. The Elasticsearch shard and index come after those, towards the end |
| *Introduction to Information Retrieval*, Manning, Raghavan and Schütze, chapters 1 and 2 | The textbook chapters on Boolean retrieval and on the term vocabulary and postings lists. Free online; see "Not checked" |

## 3. How an index is stored (P003)

| Read | Why |
|---|---|
| [`index` package guide](https://lucene.apache.org/core/10_5_2/core/org/apache/lucene/index/package-summary.html) | `IndexWriter`, `IndexReader`, "Segments and docids", then the postings and statistics APIs |
| [Index file formats](https://lucene.apache.org/core/10_5_2/core/org/apache/lucene/codecs/lucene104/package-summary.html) | Definitions, the index structure, how files are named, and the table of file extensions. This is the page to have open beside Luke in P003 |
| [`dev-docs/file-formats.md`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/dev-docs/file-formats.md) | The project's own advice on designing a file format: use little heap, avoid options, split into metadata, index data and raw data. 127 lines |
| [What is an Apache Lucene Codec?](https://www.elastic.co/blog/what-is-an-apache-lucene-codec) (2015) | What a codec is and why the format is pluggable. It counts 9 formats in a codec; `Codec.java` at the tag has 11 |
| [`Codec.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/codecs/Codec.java) (162 lines), [`Lucene104Codec.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/codecs/lucene104/Lucene104Codec.java) (217 lines) | The list of formats a codec is made of, and the current default's choice for each |
| [`IndexWriter.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/index/IndexWriter.java) (7136 lines) | Too long to read whole. Read the class comment (lines 99 to 196), then `addDocument`, `flush`, `commit` and `forceMerge` |
| [`DocumentsWriter.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/index/DocumentsWriter.java) (759 lines) | Where added documents are buffered before a flush writes a segment |
| [`SegmentInfos.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/index/SegmentInfos.java) (1284 lines) | The `segments_N` file: the list of segments that makes a commit |
| [`TieredMergePolicy.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/index/TieredMergePolicy.java) (1044 lines) | How segments are chosen for merging. Read the class comment first |
| [Visualizing Lucene's segment merges](https://blog.mikemccandless.com/2011/02/visualizing-lucenes-segment-merges.html) (2011) | Mike McCandless's videos of segments merging while Wikipedia is indexed. Written when `LogByteSizeMergePolicy` was the default; it shows where that policy struggles and introduces `TieredMergePolicy` |
| [Lucene's near-real-time search is fast!](https://blog.mikemccandless.com/2011/06/lucenes-near-real-time-search-is-fast.html) (2011) | A reader opened from the writer searches changes that are not yet committed. The opening paragraphs say that; the rest is a performance test. The `reopen()` call it uses is from that era |
| [`Directory.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/store/Directory.java) (220 lines) | The file abstraction everything above writes through |

## 4. How a query is answered (P004)

| Read | Why |
|---|---|
| [`search` package guide](https://lucene.apache.org/core/10_5_2/core/org/apache/lucene/search/package-summary.html) | "Search Basics", the query classes, then the scoring sections down to "Changing Scoring" |
| [`IndexSearcher.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/search/IndexSearcher.java) (1219 lines) | Start at `search(Query, int)` and follow it down to `searchLeaf`, which is called for each segment |
| [`TermQuery.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/search/TermQuery.java) (350 lines), [`Weight.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/search/Weight.java) (368 lines), [`Scorer.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/search/Scorer.java) (133 lines) | The chain P004 steps through: a query makes a weight, a weight makes a scorer for each segment |
| [`DocIdSetIterator.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/search/DocIdSetIterator.java) (264 lines), [`PostingsEnum.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/index/PostingsEnum.java) (145 lines) | How a posting list is walked: `nextDoc` and `advance` |
| [`Collector.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/search/Collector.java) (64 lines), [`TopScoreDocCollector.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/search/TopScoreDocCollector.java) (201 lines) | Where hits are gathered and the top k kept. The top k is a heap, which the weekday plan builds |
| [`BM25Similarity.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/search/similarities/BM25Similarity.java) (330 lines) | The scoring formula in code |
| [Practical BM25, Part 2](https://www.elastic.co/blog/practical-bm25-part-2-the-bm25-algorithm-and-its-variables) (2018) | The same formula explained term by term |
| [Faster Retrieval of Top Hits in Elasticsearch with Block-Max WAND](https://www.elastic.co/blog/faster-retrieval-of-top-hits-in-elasticsearch-with-block-max-wand) (2019) | How Lucene, from 8.0, skips documents whose score cannot be competitive for the top k. Read after the scorer chain makes sense |
| [Frame of Reference and Roaring Bitmaps](https://www.elastic.co/blog/frame-of-reference-and-roaring-bitmaps) (2015) | How posting lists and cached filters are compressed |
| [Using Finite State Transducers in Lucene](https://blog.mikemccandless.com/2010/12/using-finite-state-transducers-in.html) (2010) | What a finite state transducer is (a map from a term to an output) and where Lucene could use one, starting with the terms index. Optional at this stage |

## 5. Vectors (P005, then P013)

| Read | Why |
|---|---|
| [`KnnFloatVectorQuery.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/search/KnnFloatVectorQuery.java) (167 lines), [`AbstractKnnVectorQuery.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/search/AbstractKnnVectorQuery.java) (522 lines) | The nearest-neighbour query and the per-segment search it shares with the byte version |
| [The `demo/knn` package](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/demo/src/java/org/apache/lucene/demo/knn) | The demo's small vector example |
| [`Lucene99HnswVectorsFormat.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/codecs/lucene99/Lucene99HnswVectorsFormat.java) (340 lines) | The default vector format of the `lucene104` codec. Its class comment describes the graph file (`.vex`) and its metadata (`.vem`) |
| [`Lucene99FlatVectorsFormat.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/codecs/lucene99/Lucene99FlatVectorsFormat.java) | Its class comment describes the file the vectors themselves are in (`.vec`) |
| [`Lucene104HnswScalarQuantizedVectorsFormat.java`](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/codecs/lucene104/Lucene104HnswScalarQuantizedVectorsFormat.java) | The quantised format, which is not the default. P005 asks where quantised vectors live, so start here. Not read for this list beyond checking it exists |
| [Malkov and Yashunin, the HNSW paper](https://arxiv.org/abs/1603.09320) | The paper P013 starts from |
| [The `util.hnsw` package](https://github.com/apache/lucene/blob/releases/lucene/10.6.0/lucene/core/src/java/org/apache/lucene/util/hnsw): `HnswGraph.java` (304 lines), `HnswGraphSearcher.java` (439), `HnswGraphBuilder.java` (916) | Lucene's implementation: the graph, the search and the builder. Start with the class comment of `HnswGraph`, which maps the paper's parameter names to Lucene's. P005 only needs to know where these are; P013 reads them |

## 6. How the project is run (P010)

| Read | Why |
|---|---|
| [The Apache Way](https://www.apache.org/theapacheway/) | How Apache projects decide things |
| [Getting started as a contributor](https://community.apache.org/contributors/) | Apache's own guide to a first contribution: where things are, what can be contributed, mailing lists |
| [The contributor ladder](https://community.apache.org/contributor-ladder.html) | The roles in an Apache project, from user to committer to project management committee |
| [Who we are](https://lucene.apache.org/whoweare.html) | The committers and the project management committee |
| [News](https://lucene.apache.org/core/corenews.html), [`MIGRATE.md`](https://lucene.apache.org/core/10_5_2/MIGRATE.html) | What each release changed, and what broke between major versions |
| [luceneutil](https://github.com/mikemccand/luceneutil) | The benchmark suite a performance change is measured with, as Lucene's `CONTRIBUTING.md` asks. Its README names `knnPerfTest.py`, the vector benchmark P011 sets up |
| [Nightly benchmarks](https://benchmarks.mikemccandless.com/) | The same suite run every night against `main`, charted over time |

## Where to look for anything else

The [Lucene documentation map](lucene-docs.md) lists the docs in the repository and what each is for. It was made on 2026-12-13 from `main`, not a release tag; it names the files that are not at `releases/lucene/10.6.1`.

## Not checked

- *Introduction to Information Retrieval* is free at `nlp.stanford.edu/IR-book/`. The site would not connect from this machine on 2026-12-06, so the link is given as text. The chapter titles were checked on the Internet Archive's copy of 6 October 2026: chapter 1 is "Boolean retrieval" and chapter 2 is "The term vocabulary & postings lists".
- No talks or videos are listed. Claude could not watch one to check it, so none is given.
- Books on Lucene itself are left out. The well-known one, *Lucene in Action*, second edition, covers Lucene 3.0.1 by its publisher's page, and the code here is at 10.6.
