# Search topics: what Lucene covers, what it does not, and where OpenSearch fits

Claude wrote this on 2026-12-13; these are not Michael's notes. See also [features and algorithms](lucene-features-and-algorithms.md) and [measuring search quality](search-evaluation.md).

**How complete it is:** the Lucene column comes from going through the modules and class names at commit `dc1202fded0`. No list of "all search topics" exists, so this one can be missing things; add rows as you meet them. "No" means I found nothing built in, not that it cannot be done with Lucene.

**How checked:** OpenSearch rows without a mark were checked against [its documentation](https://docs.opensearch.org/latest/) on 2026-12-13. Rows marked † are from general knowledge and need checking. Nothing was run.

## How OpenSearch fits

Lucene is the library; OpenSearch is a distributed server built on it. An OpenSearch index is split into shards, and [each shard is a full Lucene index](https://docs.opensearch.org/latest/getting-started/intro/) made of segments. OpenSearch adds the network API, clustering and the product features.

```
your application
   │  REST / query DSL
OpenSearch: cluster, shards, replicas, aggregations, pipelines, plugins, security
   │
Lucene (one index per shard): analysis, indexing, scoring, segments, HNSW
```

For vectors, OpenSearch can use [more than one engine](https://docs.opensearch.org/latest/mappings/supported-field-types/knn-methods-engines/): Lucene (HNSW), Faiss (HNSW, IVF), NMSLIB (deprecated) and JVector (a separate plugin).

**Yes** = in the standard distribution. For OpenSearch that includes features from plugins that ship with it: k-NN, Neural Search (neural sparse, hybrid query, RRF, normalisation, `rerank`) and ML Commons (generated answers). **Parts** = building blocks; you finish the job. **Plugin** = an add-on you install or configure separately. **Lucene `main` only** = on `main` but in no 10.6.x release.

## Text analysis

| Topic | Lucene | OpenSearch |
|---|---|---|
| Tokenising, lower-casing, stop words | Yes | Yes † |
| Stemming and language analysers | Yes (`analysis/common`) | Yes † |
| Chinese, Japanese, Korean | Yes (`smartcn`, `kuromoji`, `nori`) | Plugin † |
| Unicode and locale-aware sorting | Yes (`analysis/icu`) | Plugin † |
| Phonetic matching | Yes (`analysis/phonetic`) | Plugin † |
| N-grams and shingles | Yes | Yes † |
| Synonyms | Yes | Yes |
| Part-of-speech and entity tagging | Parts (`analysis/opennlp`) | Parts (ML models) † |

## Queries

| Topic | Lucene | OpenSearch |
|---|---|---|
| Boolean, term, fielded | Yes | Yes |
| Phrase and proximity | Yes | Yes † |
| Spans and intervals | Yes (`queries`) | Yes † |
| Wildcard, prefix, regular expression | Yes | Yes † |
| Fuzzy | Yes | Yes † |
| Numeric, date and term ranges | Yes | Yes † |
| Geographic and spatial | Yes (`core`, `spatial-extras`, `spatial3d`) | Yes |
| Query string parsing | Yes (`queryparser`) | Yes (query DSL) |
| More like this | Yes (`queries`) | Yes † |
| Percolation (saved queries against new documents) | Yes (`monitor`) | Yes |
| Arbitrary substring search | Parts (n-grams, wildcard) | Parts † |
| Query rewriting rules | Parts | Yes (template queries; Querqy is a community plugin) |
| Query understanding (intent, entities) | No | Parts † |

## Ranking

| Topic | Lucene | OpenSearch |
|---|---|---|
| BM25, TF-IDF, language models, DFR | Yes | Yes † |
| Several fields as one (BM25F) | Yes (`CombinedFieldQuery`) | Yes † |
| Boosting and score functions | Yes | Yes † |
| Custom formulas | Yes (`expressions`) | Yes (scripts) † |
| Learned sparse (SPLADE-style) | Parts (`FeatureField`) | Yes (neural sparse) |
| Second-pass rescoring | Yes (`Rescorer`) | Yes |
| Reranking with a model | No | Yes (`rerank` processor) |
| Learning to rank | No | Plugin |
| Personalisation | No | Plugin (needs Amazon Personalize) |
| Learning from clicks | No | Parts (User Behavior Insights collects them) |
| Result diversity | Parts (`DiversifiedTopDocsCollector`) | Parts (collapse) † |
| Explaining a score | Yes | Yes † |

## Vectors and hybrid

| Topic | Lucene | OpenSearch |
|---|---|---|
| Approximate nearest neighbour (HNSW) | Yes | Yes |
| IVF | No; Lucene `main` only: `sandbox` wraps Faiss, IVF through a Faiss factory string | Yes (Faiss engine) |
| DiskANN-style | No | Plugin (JVector) |
| Scalar and binary quantisation | Yes | Yes † |
| Product quantisation | No; Lucene `main` only: through the Faiss wrapper in `sandbox` | Yes (Faiss) † |
| Filtered vector search | Yes | Yes † |
| Multi-vector (late interaction) | Parts (rescoring, `LateInteractionField`) | Not checked |
| Hybrid: mixing clauses | Yes (`BooleanQuery`) | Yes (hybrid query) |
| Hybrid: rank fusion (RRF) | Yes (`TopDocs.rrf`) | Yes |
| Hybrid: score combination | Parts (`BayesianScoreQuery` and `LogOddsFusionQuery`, experimental) | Yes (normalisation processor) |
| Creating embeddings | No | Plugin (ML Commons, Neural Search) |

## Shaping results

| Topic | Lucene | OpenSearch |
|---|---|---|
| Sorting | Yes | Yes † |
| Pagination and deep scrolling | Parts (`searchAfter`) | Yes † |
| Faceting | Yes (`facet`) | Yes (aggregations) |
| Nested statistics and analytics | Parts | Yes (aggregations) |
| Grouping and collapsing | Yes (`grouping`) | Yes † |
| Parent-child joins | Yes (`join`) | Yes † |
| Highlighting | Yes (`highlighter`) | Yes |
| Spelling suggestions | Yes (`suggest`) | Yes |
| Autocomplete | Yes (`suggest`) | Yes |
| Classification | Yes (`classification`) | Parts (ML) † |
| Clustering results | No | Parts † |

## Indexing and storage

| Topic | Lucene | OpenSearch |
|---|---|---|
| Inverted index, BKD trees, doc values, stored fields | Yes | Yes (from Lucene) |
| Segments and merging | Yes | Yes |
| Near-real-time search | Yes | Yes † |
| Updates and deletes | Yes (delete and re-add; doc values in place) | Yes † |
| Commits and crash safety | Yes (no write-ahead log) | Yes (adds a translog) † |
| Point-in-time views and snapshots | Parts | Yes † |
| Index sorting | Yes | Yes † |
| Pluggable storage (codecs) | Yes | Yes † |
| Transactions across documents | Parts (a commit, or one `addDocuments` call, is all or nothing within one `IndexWriter`; nothing spans indexes) | No † |
| Encryption at rest | No | Parts † |

## Running it

| Topic | Lucene | OpenSearch |
|---|---|---|
| Network API | No | Yes |
| Sharding and replication | Parts (`replicator` copies segments) | Yes |
| Cluster management and failover | No | Yes † |
| Searching across clusters | No | Yes (core; the Security plugin adds access control) |
| Searching segments in parallel | Yes | Yes † |
| Timeouts and early termination | Yes | Yes † |
| Query caching | Yes | Yes † |
| Profiling queries | Parts (`sandbox`) | Yes † |
| Access control | No | Plugin (Security) |
| Monitoring and alerting | No | Plugin |

## Getting data in, and AI features

| Topic | Lucene | OpenSearch |
|---|---|---|
| Ingest pipelines | No | Yes (ingest pipelines, Data Prepper) |
| Reading PDF, Word and similar | No | Plugin (`ingest-attachment`, Tika) |
| Web crawling | No | None found (use Apache Nutch or similar) |
| Schema and mappings | No (you choose fields in code) | Yes † |
| Generated answers (RAG) | No | Yes (processor) |
| Anomaly detection | No | Plugin |
| A user interface for searching | No (`luke` inspects indexes) | Dashboards † |
