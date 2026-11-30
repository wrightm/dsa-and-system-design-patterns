# Search

Small, simplified versions of the parts of a search engine, each compared with the real one. This list was seeded by Claude on 2026-11-28 from the weekend plan; Michael picks from it, and adds to it, as the weekend work needs.

## Foundations

- [ ] **What a search engine does, end to end** (document, analysis, index, query, score, top k)
- [ ] **Analysis: tokenisers, lower-casing, stemming, stop words** — wild: Lucene analysis
- [ ] **Text chunking by code point** (UTF-16, surrogate pairs) — wild: OpenSearch neural-search
- [ ] **Relevance measures: precision, recall, MRR, nDCG**
- [ ] **Test collections and how retrieval is evaluated** — wild: MS MARCO, BEIR

## Lexical search

- [ ] **Inverted index** — needs: hash map · wild: Lucene
- [ ] **Posting lists and their intersection** — needs: inverted index, binary search
- [ ] **Posting-list compression** (delta encoding, variable-byte, bit packing) — needs: posting lists · wild: Lucene postings format
- [ ] **Skip data in posting lists** — needs: posting lists, skip list
- [ ] **Term dictionary** — needs: trie · wild: Lucene finite-state transducer
- [ ] **TF-IDF and BM25** — needs: inverted index · wild: Lucene BM25Similarity
- [ ] **Top-k collection** — needs: heap
- [ ] **WAND and Block-Max WAND** — needs: BM25, top-k collection
- [ ] **Phrase and positional queries** — needs: posting lists
- [ ] **Suggesters and autocomplete** — needs: trie · wild: Lucene suggesters

## Index structure

- [ ] **Segments: write once, search many** — wild: Lucene
- [ ] **Flush, commit and refresh** — needs: segments
- [ ] **Segment merging and merge policies** — needs: segments, merge sort
- [ ] **Deletes and live documents** — needs: segments, bit set
- [ ] **Doc values: column storage for sorting and aggregation**
- [ ] **Stored fields**
- [ ] **Codecs: how a format is swapped** — needs: segments

## Vector search

- [ ] **Exact nearest neighbours and distance functions**
- [ ] **Recall and how approximate search is measured** — needs: exact nearest neighbours
- [ ] **HNSW** — needs: graph traversal, heap · wild: Lucene, hnswlib
- [ ] **Merging HNSW graphs** — needs: HNSW, segment merging
- [ ] **Scalar quantisation** — wild: Lucene quantised vector formats
- [ ] **k-means** — wild: FAISS
- [ ] **Inverted-file index (IVF)** — needs: k-means · wild: FAISS
- [ ] **Product quantisation** — needs: k-means · wild: FAISS
- [ ] **Binary quantisation and re-scoring** — needs: scalar quantisation
- [ ] **Filtered vector search** — needs: HNSW, bit set
- [ ] **On-disk graph indexes** — needs: HNSW · wild: DiskANN, JVector
- [ ] **SIMD distance computation**

## Hybrid search

- [ ] **Score normalisation and combination** — needs: BM25, exact nearest neighbours · wild: OpenSearch neural-search
- [ ] **Reciprocal rank fusion** — wild: OpenSearch neural-search
- [ ] **Sparse neural retrieval** — needs: inverted index
- [ ] **Late interaction and multi-vector scoring**
- [ ] **Reranking: retrieve many, rescore few**

## Distributed search

- [ ] **Shards and document routing** — needs: hashing · wild: OpenSearch
- [ ] **Scatter and gather: query phase, fetch phase, reduce** — needs: shards, top-k collection
- [ ] **Replication: document and segment** — needs: shards
- [ ] **Translog and durability** — needs: flush, commit and refresh
- [ ] **Near-real-time search** — needs: flush, commit and refresh
- [ ] **Cluster state and shard allocation**
- [ ] **Remote store and tiering**

## Ranking, AI search and personalisation

- [ ] **Learning to rank: features, judgements, pointwise, pairwise, listwise** — wild: OpenSearch learning to rank
- [ ] **LambdaMART** — needs: learning to rank, gradient boosting
- [ ] **Interleaving and online evaluation**
- [ ] **Tensor ranking expressions** — wild: Vespa
- [ ] **Retrieval-augmented generation and cited answers** — needs: hybrid search
- [ ] **Agentic search** — wild: OpenSearch ml-commons
- [ ] **Behaviour signals and personalised ranking** — wild: OpenSearch user-behavior-insights
