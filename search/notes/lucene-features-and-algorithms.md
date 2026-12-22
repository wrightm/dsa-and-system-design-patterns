# Lucene: features and the algorithms behind them

Claude wrote this on 2026-12-13; these are not Michael's notes. It follows the list of uses in the introduction to the [Lucene Core page](https://lucene.apache.org/core/).

What was checked: the classes and folders named exist in Lucene at commit `dc1202fded0` on `main` (12.0.0-SNAPSHOT), and on 2026-12-21 also at the `releases/lucene/10.6.1` tag. The code snippets have **not** been compiled or run. The descriptions of the algorithms are explanations for a newcomer, not a specification, and the scores in the BM25 example were worked out by hand. The descriptions were first written without reading the code behind them. A review on 2026-12-21 checked them against 10.6.1 and corrected two: the FST section and block-max skipping.

See also [what Lucene covers and does not](lucene-coverage.md) and [measuring search quality](search-evaluation.md).

Paths are relative to [`lucene/` in the repository](https://github.com/apache/lucene/tree/dc1202fded0/lucene). Those starting `core/.../` mean `core/src/java/org/apache/lucene/`.

Lucene is a **Java search library**, not a search server: you build search into your own program with it. Elasticsearch, OpenSearch and Solr are servers built on it.

## Part 1: features

The examples assume an `IndexSearcher searcher` over documents already indexed.

### Structured search

**What:** matching exact values and ranges, like a database `WHERE` clause.
**When it matters:** filtering by price, date, status or ID.

```java
Query query = new BooleanQuery.Builder()
    .add(KeywordField.newExactQuery("status", "active"), Occur.FILTER)
    .add(LongField.newRangeQuery("price", 10, 50), Occur.FILTER)
    .build();
TopDocs hits = searcher.search(query, 10);
```

**Where:** `core/.../document` (field types) and `core/.../search` (queries).

### Full-text search

**What:** breaking text into words, then **ranking** documents by how well they match (BM25 by default).
**When it matters:** articles, product descriptions and emails, where the best match should come first.

```java
Query query = new QueryParser("body", new StandardAnalyzer())
    .parse("\"quick fox\" OR jump*");
TopDocs hits = searcher.search(query, 10);
```

To match "running" with "run", use a stemming analyser such as `EnglishAnalyzer`.
**Where:** `core/.../analysis`, `core/.../index`, `core/.../search`, `analysis/`, `queryparser/`.

### Faceting

**What:** counting matches by category, like "Brand: Acme (12)" beside shop results.
**When it matters:** helping people narrow results.

```java
// Needs documents indexed with SortedSetDocValuesFacetField, through a FacetsConfig.
var state = new DefaultSortedSetDocValuesReaderState(reader, config);
var collected = FacetsCollectorManager
    .search(searcher, query, 10, new FacetsCollectorManager())
    .facetsCollector();
var brands = new SortedSetDocValuesFacetCounts(state, collected)
    .getTopChildren(10, "brand");
```

**Where:** `facet/`.

### Nearest-neighbour vector search

**What:** a model turns text or images into lists of numbers (**vectors**), and Lucene finds the closest ones. The usual index is an HNSW graph, so results are approximate but fast. Lucene does not supply the model.
**When it matters:** search by meaning ("cheap flights" finds "low-cost airfare"), recommendations, retrieval for AI assistants.

```java
float[] queryVector = embed("cheap flights");   // your model
TopDocs hits = searcher.search(
    new KnnFloatVectorQuery("embedding", queryVector, 10), 10);
```

**Where:** `core/.../util/hnsw`, and the `Knn*Query` classes in `core/.../search`.

### Spell correction

**What:** "did you mean?", based on words in your index.
**When it matters:** typos that would otherwise return nothing.

```java
SuggestWord[] words = new DirectSpellChecker()
    .suggestSimilar(new Term("body", "lucen"), 5, reader);
```

**Where:** `suggest/`, package `search.spell`.

### Query suggestions

**What:** autocomplete while someone types.
**When it matters:** search boxes, where it saves typing and steers people to queries that work.

```java
// suggester: an AnalyzingInfixSuggester already built
var results = suggester.lookup("lap", 5, true, false);
```

**Where:** `suggest/`, package `search.suggest`.

**To try these:** `demo/src/java/org/apache/lucene/demo` has `IndexFiles.java`, `SearchFiles.java`, and `facet` and `knn` folders.

## Part 2: algorithms

Most examples use three documents:

> **1:** "the quick brown fox"  **2:** "the lazy dog"  **3:** "quick quick dog"

### Inverted index

Like the index at the back of a book: it maps each word (**term**) to the documents containing it.

```
brown → 1      dog → 2, 3      quick → 1, 3 (twice in 3)
fox   → 1      lazy → 2        the → 1, 2
```

Searching "quick" jumps straight to documents 1 and 3 without reading every document. **Fielded search** keeps separate entries for `title`, `author` and so on.
**Where:** `core/.../index`, `core/.../codecs`.

### BM25, the default ranking

Scores each match using three ideas: rare words count more; repeats help, but each adds less than the one before; and shorter documents get a boost, as the word is a bigger part of them.

Searching "quick":

| Document | Times found | Length | Score |
|---|---|---|---|
| 3 | 2 | 3 words | 0.30 |
| 1 | 1 | 4 words | 0.20 |

Document 3 comes first.
**Where:** `core/.../search/similarities/BM25Similarity.java`.

### Vector space model

Treats the query and each document as lists of word weights (classically **TF-IDF**: how often here, times how rare overall) and ranks by how closely they point the same way. An older, simpler alternative to BM25.
**Where:** `core/.../search/similarities/ClassicSimilarity.java`.

### Skipping documents: WAND and MaxScore

Keep a small heap of the best 10 so far. For each block of documents the index stores its best (term frequency, norm) pairs, called impacts, where the norm encodes the document's length (`codecs/Impact.java`). It does not store scores, because a score depends on the query. At query time the scorer turns the impacts into the highest score the block could reach, and blocks that cannot beat the 10th best are skipped. If the 10th best is 4.0 and a block can reach at most 3.1, it is not read. Skipping starts only once Lucene no longer has to count every hit exactly: by default after 1,000 hits (`TOTAL_HITS_THRESHOLD` in `IndexSearcher.java`).
**Where:** `core/.../search/WANDScorer.java`, `MaxScoreBulkScorer.java`.

### Positions: phrase and proximity

The index also records where each word appears. In document 1, "quick brown" are next to each other, so the phrase matches. "quick fox" matches only if a gap of one is allowed.
**Where:** `core/.../search/PhraseQuery.java`.

### FST (finite state transducer)

A compact map of words that shares common beginnings and endings. "stop" and "stops" share `s-t-o-p`, so typing "sto" walks three steps and finds both. Used by suggesters and some analysis components. Older codecs, now in `backward-codecs/`, used one as the terms index. The current terms index (`codecs/lucene103/blocktree`, used by the default codec) has its own trie instead (`TrieBuilder`, `TrieReader`) and does not use FST.
**Where:** `core/.../util/fst`, `suggest/` (`AnalyzingSuggester`).

### Automata: wildcard and fuzzy

A small state machine that accepts the words matching a pattern. Lucene runs it against the sorted terms and skips ranges that cannot match. `qu*k` accepts "quick". A fuzzy search for "quik" accepts words one edit away, including "quick" (a **Levenshtein automaton**).
**Where:** `core/.../util/automaton`.

### BKD tree: ranges

Repeatedly splits numbers or map points into blocks, each knowing its minimum and maximum. For price 10 to 50, a block holding 60 to 90 is skipped and one holding 20 to 30 is taken whole.
**Where:** `core/.../util/bkd`.

### Doc values: sorting and facets

The reverse of the inverted index: a column listing each document's value.

```
price:  doc1=30   doc2=10   doc3=20   → sorted: 2, 3, 1
```

Facets count these values across the matches.
**Where:** `core/.../codecs/lucene90/Lucene90DocValuesFormat.java`, `facet/`.

### HNSW: vectors

A graph linking each vector to its near neighbours, with a few sparse upper layers for long jumps. A search hops towards the query, then looks around closely. With query `[1, 0]`, document A `[0.9, 0.1]` is much nearer than B `[0, 1]`. HNSW finds A without comparing every vector, though it can occasionally miss the best one.
**Where:** `core/.../util/hnsw`.

### Block join, grouping and highlighting

- **Join:** parent and child documents are stored side by side, so a matching "size M" variant leads to its product (`join/`).
- **Grouping:** keeps the best hits per group, such as three per author (`grouping/`).
- **Highlighting:** finds where terms matched and marks them, "the **quick** brown fox" (`highlighter/`).

### Segments and merging

New documents go into new, unchangeable files called **segments**. Deletes are only marked. Background merges combine small segments and drop deleted documents. Searches keep reading a stable set while writes continue, and new documents appear when the reader is reopened.
**Where:** `core/.../index` (`TieredMergePolicy.java`).

### Searching several indexes

Each returns its own top results, and these are merged by score (`core/.../search/TopDocs.java`).

### Codecs and compression

A codec defines how data is written to disk, and it can be swapped. Document IDs `1000, 1003, 1004, 1010` are stored as differences, `1000, 3, 1, 6`, which need fewer bits.
**Where:** `core/.../codecs`.

## Suggested order to learn

Inverted index, BM25, segments, then whichever interests you.
