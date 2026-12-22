# Measuring search results: quality and speed

Claude wrote this on 2026-12-13; these are not Michael's notes. Tool activity was checked on that day and will change. No tool here was installed or run.

Keep two questions apart:

- **Quality:** are the right results near the top?
- **Speed and recall:** how fast is it, and how much does the approximate search miss?

## The metrics

You need **queries**, documents and **judgements** saying which documents are relevant to each query.

Say a query returns three documents with relevance grades 0, 3, 2 (0 = irrelevant), and these are the only relevant ones.

| Metric | Meaning | Here |
|---|---|---|
| Precision@3 | Share of the top 3 that are relevant | 2/3 |
| Recall@3 | Share of all relevant documents found in the top 3 | 2/2 |
| MRR | 1 ÷ position of the first relevant result, averaged over queries | 1/2 |
| MAP | Precision at each relevant result, summed and divided by the number of relevant documents (so one never retrieved counts as 0), then averaged over queries | (1/2 + 2/3) ÷ 2 = 0.58 |
| nDCG@3 | Graded relevance, discounted lower down, compared with the ideal order | about 0.68 |

nDCG here adds `grade ÷ log2(position + 1)`: 2.89 for this order against 4.26 for the ideal 3, 2, 0. Some tools use `2^grade − 1` as the gain, so compare numbers only from the same tool.

For **vector search**, "recall" usually means something narrower: how many of the true nearest neighbours (found by comparing everything) the approximate search returned.

## What Lucene uses

- [`lucene/benchmark`, package `quality`](https://github.com/apache/lucene/tree/dc1202fded0/lucene/benchmark/src/java/org/apache/lucene/benchmark/quality): runs TREC-style queries and judgements and reports precision at N, average precision, MRR and recall. Its MRR only counts a first relevant hit in the top 5 (`QualityStats.addResult`), so it is MRR@5 and will not match trec_eval's. I found no nDCG in Lucene's Java sources.
- [luceneutil](https://github.com/mikemccand/luceneutil), a separate repository: speed benchmarks, and `knnPerfTest.py` for vector recall against exact neighbours, latency and CPU.
- `lucene/benchmark-jmh`: microbenchmarks.
- The test suite checks correctness, not relevance.

## What OpenSearch uses

| Tool | Measures |
|---|---|
| [Search Relevance Workbench](https://docs.opensearch.org/latest/search-plugins/search-relevance/evaluate-search-quality/) | Coverage, precision, MAP, nDCG; judgements from user behaviour or a language model |
| [Rank evaluation API](https://docs.opensearch.org/latest/api-reference/search-apis/rank-eval/) | Precision, recall, MRR, DCG and expected reciprocal rank over documents you have rated; its DCG uses `2^grade − 1` as the gain. The docs page does not list them all; the [`rank-eval` module's source](https://github.com/opensearch-project/OpenSearch/tree/3.10.1/modules/rank-eval/src/main/java/org/opensearch/index/rankeval) does (`RecallAtK`, `MeanReciprocalRank`, and the gain in `DiscountedCumulativeGain.java:180`) |
| [OpenSearch Benchmark](https://docs.opensearch.org/latest/benchmark/) | Throughput and latency; recall for vector workloads |

Elasticsearch has a [matching rank evaluation API](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval) and uses [Rally](https://github.com/elastic/rally) for benchmarking.

## Elsewhere: quality

| Tool | Use it for | Latest activity seen |
|---|---|---|
| [trec_eval](https://github.com/usnistgov/trec_eval) | The reference implementation of ranking metrics | December 2026 |
| [ir-measures](https://github.com/terrierteam/ir_measures) | One Python interface to many metric tools | October 2026 |
| [ranx](https://github.com/AmenRa/ranx) | Comparing runs, significance tests, fusion | August 2025 |
| [pytrec_eval](https://github.com/cvangysel/pytrec_eval) | trec_eval from Python (old) | 2020 |
| [BEIR](https://github.com/beir-cellar/beir) | Testing retrieval across many datasets | October 2025 |
| [Anserini](https://github.com/castorini/anserini), [Pyserini](https://github.com/castorini/pyserini) | Reproducible research baselines; Anserini is built on Lucene | December 2026 |
| [MTEB](https://github.com/embeddings-benchmark/mteb) | Choosing an embedding model | December 2026 |
| [Quepid](https://github.com/o19s/quepid) | Teams rating results by hand | December 2026 |
| [Rated Ranking Evaluator](https://github.com/SeaseLtd/rated-ranking-evaluator) | Existing RRE setups | November 2025 |
| [Ragas](https://github.com/vibrantlabsai/ragas), [DeepEval](https://github.com/confident-ai/deepeval) | Testing generated answers (RAG) | late 2026 |
| [Nuggetizer](https://github.com/castorini/nuggetizer) | Whether a generated answer covers the key facts | April 2026 |

## Elsewhere: speed and vector recall

| Tool | Use it for |
|---|---|
| [big-ann-benchmarks](https://github.com/harsha-simhadri/big-ann-benchmarks) | Billion-scale and practical vector search |
| [VectorDBBench](https://github.com/zilliztech/VectorDBBench) | Comparing vector databases, including cost |
| [ANN-Benchmarks](https://github.com/erikbern/ann-benchmarks) | Older comparisons; it says it is no longer maintained and points to [VIBE](https://github.com/vector-index-bench/vibe) (not checked) |
| [Qdrant's benchmark](https://github.com/qdrant/vector-db-benchmark) | Run by a vendor, so read with that in mind |

## Judged datasets

Check the licence before using or republishing any of these, especially in a public repo.

| Dataset | Restriction |
|---|---|
| [TREC collections](https://trec.nist.gov/data.html) | Varies by track; some need a signed agreement |
| [MS MARCO](https://microsoft.github.io/msmarco/) | Non-commercial research only |
| [BEIR collections](https://github.com/beir-cellar/beir) | Each has its own licence; not checked individually |
| [Amazon ESCI](https://github.com/amazon-science/esci-data) | Repository is Apache 2.0 |

## A first experiment

1. Pick one small judged collection whose licence you are happy with.
2. Index it with Lucene and write each query's results in TREC run format.
3. Score BM25 with trec_eval (nDCG@10, recall@100).
4. Add vector search, then combine the two with `TopDocs.rrf`.
5. Compare the three, and look at individual queries where they disagree, not only the averages.
