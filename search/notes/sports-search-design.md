# Sports and betting search: design draft

Written by Claude on 2026-12-13 from a design conversation with Michael. **Michael chose architecture option A and asked for every query category and a strong evaluation pipeline. He approved this design on 2026-12-13. Nothing is built yet; the first plan is [sports-search-plan-1.md](sports-search-plan-1.md).**

It is an illustration for learning search. Teams, players and past results are real where the licence allows. The betting operator, markets and odds are invented. No real operator's data, names or systems are used.

## Purpose

Search one catalogue of sports, players, teams, venues, games, betting markets, stats and news that changes before, during and after events, and use it to learn how search works and how a design holds up as the questions get harder.

Not in scope: taking bets, pricing, recommending bets, or copying any real site.

## Queries

| Category | Example | Needs | Difficulty |
|---|---|---|---|
| Find a thing | `mahomes` | BM25, aliases, fuzzy matching | low |
| Browse and filter | "NFL passing props today" | structured filters, facets | low |
| Live state | "close games in the fourth" | fast-changing values, event stream | medium |
| Relationships | "props in windy games" | copied fields or joins | medium |
| Analysis | "averaging 280+ over five games" | pre-computed totals | medium to high |
| Loose meaning | "news Allen may miss Sunday" | embeddings, hybrid, re-ranking | medium to high |
| Summary | "what's the story before kickoff?" | retrieval and a language model, with citations | high |
| Assistant | "and how does that affect his receivers?" | tools, memory, several searches | very high |
| Alerts | "tell me if it gets close" | stored queries matched against events | medium |

## Domain model

```
Sport
 └─ Competition
     └─ Season
         └─ Stage                 regular season, playoffs, round
             └─ Event             game, match, race
                 ├─ Participation one competitor in one event: line-up, result, stats
                 └─ Market        a question about something that will be recorded
                     └─ Selection a possible answer: line, price

Participant = Team or Person
Membership  = Person in Team, from a date to a date
Venue, Conditions (weather), Availability (injury), News item
```

- A participation carries the stats, as in [IPTC Sport Schema](https://sportschema.org/schema-overview/).
- A market attaches to an event, a participation or a season. Settlement reads the value the question asked about.
- Lines, prices, market status and settlement rules exist only on the betting side.
- Store when something was true and when it became known.
- Start with NFL, football and tennis: large rosters; draws and transfers; no teams and nested tournaments.

The betting side is from Claude's general knowledge. No exchange or odds-feed documentation could be read.

## Data

Generated, as a **replayable stream of events** and not a snapshot: `fixture`, `roster change`, `injury`, `news`, `kickoff`, `score`, `stat`, `market suspended`, `final`, `settled`. Each event has a time and a version number. Older versions that arrive late are ignored.

Real teams, players and past results, as Michael chose, within these rules. They come from searching licence and privacy pages, not from legal advice, and each source's licence is read before it is used.

| Data | Source | Rule |
|---|---|---|
| Names, teams, venues | [Wikidata](https://www.wikidata.org/wiki/Wikidata:Licensing), CC0 | use freely |
| Football results | [openfootball](https://github.com/openfootball/football.json), stated public domain | use freely |
| NFL play by play | [nflverse-data](https://github.com/nflverse/nflverse-data), reported CC BY 4.0, some files CC BY-SA | credit it; fetch by script, do not commit; rights in the underlying data are unclear |
| Tennis | Jeff Sackmann's sets, CC BY-NC-SA 4.0, availability uncertain | leave until a source is confirmed |
| News | written by the generator from the facts above, marked as generated | do not copy articles: the events are public, the text is not ours |
| Injuries and rumours | invented, about **invented** players and teams only | no real person's health data; a public report does not remove [data protection](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/special-category-data/what-are-the-rules-on-special-category-data/) |

The live stream replays real past matches. Markets and odds on them are invented and marked so.

## Documents

One flat document per player, team, event, market and news item. Related names and ids are copied in. Nesting is a later experiment.

| Data | Changes | Where it goes |
|---|---|---|
| Names, nicknames, venues | rarely | indexed text |
| Rosters, injuries, news, weather | minutes to hours | replace the document by id |
| Status, period, margin | seconds | numeric doc values only, updated with `updateNumericDocValue` |
| Scores, prices, most stats | constantly | outside the index, looked up by id |

`IndexWriter.updateNumericDocValue` only updates a field that is numeric doc values and nothing else (`IndexWriter.java:1976` at `releases/lucene/10.6.1`), so that field cannot also be an indexed term. It also refuses a field the index is sorted by (lines 1977 to 1983). An update writes a new generation of that field's values for the segment; it does not rewrite the document. That leaves two ways to hold `status`, to be measured against each other:

- An indexed keyword, with the document replaced when it changes. `status:live` is then a fast term filter.
- A numeric code in doc values only, updated without replacing the document. The filter is then a slow query (`NumericDocValuesField.newSlowExactQuery`), which is affordable only when other clauses, such as sport or date, have already narrowed the documents.

Period and margin are only read for ranking and display, so doc values only suits them either way.

Nicknames for people and teams go in an `aliases` field. Betting jargon is expanded at query time. Misspellings are handled by text clean-up, then fuzzy matching ranked below exact, then sound-alike matching only if tests call for it.

## What companies have published

Read through a tool that summarises pages, so check any figure before quoting it. Performance numbers are the companies' own.

| Company | What it shows us |
|---|---|
| [Uber](https://uber.com/blog/how-uber-indexes-streaming-data-with-pull-based-ingestion-in-opensearch/) | Shards pull from Kafka; pushing failed under spikes; out-of-order updates needed version numbers |
| [Yelp](https://engineeringblog.yelp.com/2025/05/nrtsearch-v1-release.html) | A Lucene service where replicas copy the primary's segments; migrated with a dark launch and staged traffic |
| [Airbnb](https://arxiv.org/html/2601.06873v1) | Retrieval uses the previous day's price and availability; a later filter applies current values |
| [Twitter](https://cs.uwaterloo.ca/~jimmylin/publications/Busch_etal_ICDE2012.pdf) (2012) | One writer and many readers on the in-memory segment |
| [Instacart](https://company.instacart.com/tech-innovation/building-the-intent-engine-how-instacart-is-revamping-query-understanding-with-llms) | Common queries understood ahead of time and cached; a small model for the rest; outputs checked against the catalogue |
| [Spotify](https://research.atspotify.com/2025/9/you-say-search-i-say-recs-a-scalable-agentic-approach-to-query-understanding) | A small model routes each query to one or more tools |
| [Yelp answers](https://engineeringblog.yelp.com/2026/03/building-baa-from-prototype-to-product.html) | Keyword retrieval plus structured facts, then a cited answer; judged daily by models tuned on human labels |
| [Google AI Mode](https://blog.google/products/search/ai-mode-search/) | Several searches at once, then one answer with links; falls back to ordinary results when unsure |

The patterns that carry over:

- A replayable log between producers and the index, with versioned writes that are safe to repeat.
- Slow features computed in batches; volatile values applied late.
- Common work done ahead of time; live model calls kept for the unusual query.
- Migrations run both systems side by side before switching.

Nothing was found on how cached summaries are invalidated when their facts change. That is ours to design.

## Architecture options

### A. One Java process with embedded Lucene

```
event log (file) → indexer → IndexWriter → SearcherManager → query service
                        └──→ live store (scores, prices) ───┘
```

- For: every Lucene behaviour is visible; runs on a laptop; fast to change.
- Against: no replication or sharding.

### B. Lucene with a separate writer and searchers

Kafka feeds one indexer; searchers copy its segments, as Nrtsearch does.

- For: teaches replication and freshness across machines.
- Against: much of the work is plumbing.

### C. OpenSearch

Events go to OpenSearch, with search pipelines for hybrid queries.

- For: distribution, REST and vector search come ready; useful for the OpenSearch goal.
- Against: hides the Lucene behaviour this is meant to teach.

**Chosen: A** (Michael, 2026-12-13), **with three seams** so B or C can follow without a rewrite:

1. The event log is the only input, so any engine can be filled by replaying it.
2. Query understanding produces an engine-neutral request.
3. The judged queries run against a search interface, not against Lucene.

C then becomes a comparison: load the same events, run the same queries, compare results and freshness.

## Query understanding

A pipeline of small stages, each replaceable, each writing what it decided to a trace:

```
normalise → correct spelling → link entities → classify intent → fill slots → query plan
```

The plan is engine-neutral: intent, entity ids, filters, sort, time. For example `cmc anytime td` becomes intent `find_market`, player Christian McCaffrey, market type anytime touchdown, status open.

Each stage starts simple and is replaced only when the evaluation says it limits results:

| Stage | First version | Later, if measured to be needed |
|---|---|---|
| Spelling | edit distance against known names | a model using context |
| Entities | alias dictionary, longest match | ranking candidates by popularity and fixtures |
| Intent | hand-written rules | a small classifier; a language model for the unusual query |
| Slots | patterns for dates, lines and market words | a model, with output checked against the catalogue |

## Retrieval, ranking and answers

```
query plan → retrieve (words | meaning | filters | stats) → merge and re-rank
           → summarise (optional) → converse (optional)
```

Rules for the last two layers:

1. Numbers come from lookups, never from a model's memory.
2. Every claim cites a document or a stat line.
3. Every answer says what time it is true as of, and records the event versions it used, so a cached one expires when they change.
4. It reports facts and does not recommend bets.

## Priority and build order

The order follows dependence: entity linking serves almost every later query, and evaluation has to exist before anything it is meant to guide.

| Order | Intent | Main techniques | Depends on |
|---|---|---|---|
| 0 | (evaluation harness and data generator) | event replay, judged queries, metrics, comparison report | nothing |
| 1 | Find a thing | analysis, aliases, BM25 with field weights, fuzzy, prefix | 0 |
| 2 | Browse and filter | slot filling, filters, facets | entity linking |
| 3 | Live state | replay, doc values, refresh | filters |
| 4 | Relationships | copied fields; block join as an experiment | entity linking |
| 5 | What's popular or relevant now | popularity and time signals mixed into ranking; learned ranking later | judged ranking queries |
| 6 | Analysis | query templates over pre-computed totals | entities, slots |
| 7 | Loose meaning | embeddings, HNSW, hybrid fusion, re-ranking | a lexical baseline |
| 8 | Alerts | Lucene `monitor` | query plans, live events |
| 9 | Summaries | retrieval plus a language model, with citations | 3, 6, 7 |
| 10 | Assistant | routing, tools, several searches, memory | all of the above |

A stage is finished when its own queries reach their target and every earlier category still passes. Orders 9 and 10 are in scope and come last; much of their work is outside Lucene.

## The evaluation pipeline

```
event log → build index at time T → run queries → trace every stage
          → score → compare with baseline → failure report → pass or fail
```

### Judged queries

Each has an id, text, category, time in the replay, expected intent, entities and slots, and graded relevant documents.

Because the data is generated, **exact answers for find, filter, live and analysis queries can be computed from the event log** by code that shares nothing with the search path. Graded judgements by hand are needed for ranking and loose meaning.

Sources, in order: hand-written; templates filled from the catalogue; typo and nickname variants; paraphrases from a language model, checked by hand; queries Michael types while using it.

Keep a **development set** to work against and a **held-out set** run rarely. Hold out whole templates and some players, or the system only learns the templates.

### Metrics by layer

| Layer | Measure |
|---|---|
| Understanding | intent accuracy; entity precision and recall; exact slot match |
| Retrieval | recall at k |
| Ranking | first result right, MRR, nDCG@10 |
| Live | correct state at time T; event-to-searchable delay |
| Answers | claims supported, citations correct, key facts present, refuses when it cannot know |
| System | p50 and p99 latency, index size, cost per query |

### Knowing where to improve

1. **Attribute each failure** to the first stage whose output was wrong, from the trace.
2. **Measure headroom:** give one stage the correct answer and rerun. The gain is the most that fixing that stage can buy.
3. **Choose by** headroom, how much that category matters, and the cost of the fix.
4. **Change one thing**, compare paired per query with a randomisation test, and read the wins and the worst losses.
5. **Keep or drop**, and record why. A fixed failure becomes a regression query.

### Knowing when

- Work on a stage when a category is below target, a change makes one worse, or new data or a new query type appears.
- Stop when the headroom is smaller than the noise, or costs more than it is worth.
- Run the same build twice first, so noise is known.
- Small sets catch breakage, not small gains.

### What it cannot tell you

There are no real users, so no clicks, A/B tests or interleaving. Simulated clicks would only reflect the assumptions put into them. Weights for how much a category matters are Michael's choice.

The metrics are written here first and cross-checked against `trec_eval` or `ir-measures`.

## Claude's calls, to change if wrong

- **Local first.** Orders 0 to 8 run offline with no paid service, so results repeat. Hosted models are optional later, with their outputs cached.
- **Judging.** Computed answers wherever possible, and a small hand-judged set for ranking and loose meaning. A model may judge only after it has been checked against a sample of Michael's own labels.

## How it is run

- **Alongside the weekend plan** (Michael, 2026-12-13). The plan is unchanged. The aim is long-term: to become expert in search, Lucene and OpenSearch, and to contribute upstream.
- **Who writes what** (agreed 2026-12-13): Claude writes the data generator; Michael writes the search and evaluation code, with Claude walking him through it.

## Open questions

1. Targets for each category, set after the first baseline run.
2. One second is the assumed target for an event to show in search.

## Left for when the work starts (review, 2026-12-21)

A review of this design and plan 1 found these. Michael chose to settle them when the sports search work starts.

1. **Who writes what.** Plan 1 gives Claude Task 3, the judged-query generator, which is evaluation code. It also gives Claude the rule in Task 1's `EventLog.at` that a late, older version is ignored, which is a core idea of the live-state topic. Either move them to Michael, or record here that they are Claude's by agreement.
2. **Design and plan 1 disagree:**
   - Tennis: in scope at "Start with NFL, football and tennis", but deferred under data sources and in plan 1.
   - Held-out queries: the design holds out whole templates and some players; plan 1 splits only by an entity's id hash.
   - Event types: plan 1's `upsert` is not in the design's list of events.
   - Event times: the design stores when something was true and when it became known; plan 1's `Event` has one `time`.
