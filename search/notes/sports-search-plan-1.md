# Sports search, plan 1: data and evaluation harness

> **For agentic workers:** REQUIRED SUB-SKILL: use superpowers:executing-plans, and only for Tasks 1 to 3. Tasks 4 to 7 are Michael's: walk him through them and do not write them for him.

Written by Claude on 2026-12-13.

**Goal:** a real catalogue of teams, players and venues, a set of judged "find a thing" queries, and a harness that scores any searcher and compares two runs.

**Architecture:** Wikidata becomes a log of `upsert` events. A generator writes judged queries from the catalogue without using any search code. The harness runs them through a `Searcher` interface; the first searcher only matches exact names, so there is something to beat.

**Tech stack:** Java 25, the JDK only (files are TSV), JUnit 5, AssertJ. No Lucene until plan 2.

**Spec:** [sports-search-design.md](sports-search-design.md), build order 0.

## Global constraints

- Package `learn.search.sportssearch`; code in `search/src/main/java/learn/search/sportssearch/`, tests in the matching `src/test` folder.
- Warnings fail the build. Run `./gradlew spotlessApply` before `./gradlew :search:test`.
- Nothing from any betting operator. Real names only from Wikidata (CC0). No health data.
- The query generator never calls search code.
- British spelling; British and American football are `FOOTBALL` and `NFL`.
- Work on branch `sports-search` from `origin/main`.

## Review focus

1. **Accented names** (`Ødegaard` typed as `Odegaard`): a judged variant, never a crash. Task 3.
2. **Two entities with one name:** both are relevant. Task 3.
3. **Blank query:** no results, no error. Task 5.
4. **No results or nothing relevant:** every metric is 0, never `NaN`. Task 4.
5. **Tabs, `|` or newlines in a source name:** replaced by a space, so the TSV stays readable. Task 1.

Not in this plan: kickoffs, scores and live replay (order 3), query understanding and failure attribution (plan 2), tennis.

---

### Task 0: Branch and scaffold (together)

- [ ] Run `git status` first. If there are uncommitted changes, decide where they go before switching. Then `git switch -c sports-search origin/main`.
- [ ] `scripts/new-topic.sh search sports-search "Sports search"`, and remove the placeholder test once Task 1 adds a real one.
- [ ] Add the topic to `topics/search.md`, move its entries from `docs/question-inbox.md` into the new `NOTES.md`, then run `python3 scripts/check-docs.py` and `check-links.py`.

---

### Task 1: Model and event log (Claude)

**Files:** `Entity.java`, `Event.java`, `EventLog.java`; test `EventLogTest.java`.

**Produces:**

```java
enum Kind { TEAM, PLAYER, VENUE }
enum Sport { FOOTBALL, NFL }
record Entity(String id, Kind kind, Sport sport, String name, List<String> aliases, String teamId, int sitelinks) {}
record Event(Instant time, long version, Entity entity) {}
// EventLog
static List<Event> read(Path file) throws IOException;
static void write(Path file, List<Event> events) throws IOException;
static Map<String, Entity> at(List<Event> events, Instant time);
```

TSV columns: `time, version, type (upsert), id, kind, sport, name, aliases (| between), teamId (empty for a team), sitelinks`.

- [ ] Write failing tests: `roundTripsAnEntity`; `ignoresAnOlderVersionThatArrivesLater` (versions 2 then 1, `at` returns 2); `ignoresEventsAfterTheTime`; `replacesTabsPipesAndNewlinesInNames`.
- [ ] Run `./gradlew :search:test --tests 'learn.search.sportssearch.*'`: fails to compile.
- [ ] Implement, run again: passes. Commit.

### Task 2: Catalogue from Wikidata (Claude)

**Files:** `CatalogueBuilder.java`, `WikidataDownload.java`, `GenerateData.java`; `search/build.gradle.kts` (task `generateData`, working directory the repo root); test `CatalogueBuilderTest.java` with a few hand-written rows.

**Consumes:** Task 1. **Produces:** `static List<Entity> build(Sport sport, Map<Kind, List<String>> entityRows, List<String> nameRows)`, sorted by id, and `search/data/sports/events.tsv` (time `2026-12-13T00:00:00Z`, version 1).

Entity rows are `?id ?team ?links`; name rows are `?id ?name ?isLabel`, in SPARQL TSV form. Player query, for Premier League (`wd:Q9448`, occupation `wd:Q937857`) and NFL (`wd:Q1215884`, `wd:Q19204627`):

```sparql
SELECT DISTINCT ?id ?team ?links WHERE {
  ?team p:P118 ?s . ?s ps:P118 wd:LEAGUE .
  FILTER NOT EXISTS { ?s pq:P582 [] }  FILTER NOT EXISTS { ?team wdt:P576 [] }
  ?team wdt:P31/wdt:P279* wd:Q847017 .
  ?id p:P54 ?m . ?m ps:P54 ?team ; pq:P580 ?from .
  FILTER(?from > '2018-01-01'^^xsd:dateTime)  FILTER NOT EXISTS { ?m pq:P582 [] }
  ?id wdt:P106 wd:OCCUPATION ; wikibase:sitelinks ?links .
  FILTER NOT EXISTS { ?id wdt:P570 [] }
}
```

Teams are the ones the players point to (this drops four NFL entries for teams with no players); venues are their `wdt:P115`. Names come from `rdfs:label` and `skos:altLabel` with language `en` or `mul`. A failed or non-200 download throws and leaves the existing file alone. Raw downloads go in `search/build/`.

On 2026-12-13 the player query gave 395 players at 20 clubs and 301 at 32 NFL teams. **That is well short of full squads**; it is enough for this plan.

- [ ] Write failing tests: `readsNameAndAliases`; `takesTeamsOnlyFromPlayers`; `skipsAnEntityWithoutALabel`; `sortsById`.
- [ ] Keep `generateData` out of `build`: it downloads from the network, so it runs only when asked.
- [ ] Implement, pass, run `./gradlew :search:generateData`, check 20 and 32 teams. Commit the code and `events.tsv`.
- [ ] Add `search/data/sports/` to `search/README.md`, saying what it holds and where it comes from (Wikidata, CC0). Do this in the same pull request.

### Task 3: Judged "find a thing" queries (Claude)

**Files:** `JudgedQuery.java`, `JudgedQueries.java`, `QueryGenerator.java`; test `QueryGeneratorTest.java`.

**Produces:**

```java
record JudgedQuery(String id, String category, String variant, String split, Instant time, String text, Map<String, Integer> relevant) {}
static List<JudgedQuery> JudgedQueries.read(Path file) throws IOException;
static void JudgedQueries.write(Path file, List<JudgedQuery> queries) throws IOException;
static List<JudgedQuery> QueryGenerator.find(Map<String, Entity> catalogue, Instant time);
```

Written to `search/data/sports/judged.tsv`: `id, category (find), variant, split, time, query, relevant (id:grade, comma between)`. Every grade is 1.

| Variant | Query | Relevant |
|---|---|---|
| `name` | full name | every entity with that name or alias, ignoring case |
| `alias` | up to 3 aliases | the same rule |
| `surname` | last word, players only | every player with that last word or alias |
| `typo` | one swap, drop or double in a name of 5+ letters, seeded by id; never a real name or alias | as the name |
| `ascii` | name without accents, `Ø` to `O`, only if different | as the name |
| `prefix` | first 5 characters of a longer name, only if 10 or fewer match | every name or alias starting with it |

`split` is `held` if any relevant entity has `Math.floorMod(id.hashCode(), 5) == 0`, else `dev`.

- [ ] Write failing tests: one per row; `sharedNameMakesBothRelevant`; `accentedNameGetsAnAsciiVariant`; `sameInputGivesSameOutput`.
- [ ] Implement, pass, regenerate, commit.

---

### Task 4: Metrics (Michael)

**Files:** `Metrics.java`; test `MetricsTest.java`.

**Produces:** `static double hitAt1(List<String> ranked, Map<String, Integer> relevant)`, `reciprocalRank(same)`, `recallAt(same, int k)`, `ndcgAt(same, int k)`. nDCG uses the grade as the gain and `log2(rank + 1)` as the discount, as `trec_eval` does.

- [ ] Write failing tests:

```java
// ranked [a, b, c], relevant {b=1}
assertThat(hitAt1).isZero();
assertThat(reciprocalRank).isEqualTo(0.5);
assertThat(recallAt10).isEqualTo(1.0);
assertThat(ndcgAt10).isCloseTo(0.6309, within(1e-4));
// ranked [a, b], relevant {a=1, b=2}
assertThat(ndcgAt10).isCloseTo(0.8597, within(1e-4));
// ranked [], and separately relevant {}: all four metrics are 0
```

- [ ] Work one nDCG value out by hand before running anything.
- [ ] Implement, pass, commit.

### Task 5: Searcher and baseline (Michael)

**Files:** `Searcher.java`, `SearchResult.java`, `ExactNameSearcher.java`; test `ExactNameSearcherTest.java`.

**Produces:**

```java
interface Searcher { SearchResult search(String query, int k); }
record SearchResult(List<String> ids, List<String> trace) {}
// new ExactNameSearcher(Collection<Entity> entities)
```

Exact full name, ignoring case; no aliases. Ties: more sitelinks first, then id. The trace says what was matched.

- [ ] Write failing tests: `findsByNameIgnoringCase`; `doesNotMatchAnAlias`; `blankQueryReturnsNothing`; `ordersSameNameBySitelinks`; `returnsAtMostK`.
- [ ] Implement, pass, commit.

### Task 6: Run and report (Michael)

**Files:** `QueryScore.java`, `Evaluation.java`, `Evaluate.java`; `search/build.gradle.kts` (task `evaluate`); test `EvaluationTest.java`.

**Produces:**

```java
record QueryScore(String queryId, String category, String variant, double hit1, double rr, double recall10, double ndcg10) {}
static List<QueryScore> Evaluation.run(Searcher searcher, List<JudgedQuery> queries, String split);
static String Evaluation.report(List<QueryScore> scores);
```

`evaluate` runs the `dev` split with k = 10, prints count and means per category and variant, and writes `search/build/eval/scores.tsv`, `run.txt` (`qid Q0 id rank score tag`, score = 11 - rank) and `qrels.txt` (`qid 0 id grade`).

- [ ] Write failing tests with a fake searcher: `scoresOnlyTheAskedSplit`; `queryWithNoResultsScoresZeroAndStillCounts`; `reportHasOneRowPerVariant`.
- [ ] Implement, pass, run `./gradlew :search:evaluate`. **Predict each variant's score first.**
- [ ] Cross-check: `pipx run --spec ir-measures ir_measures search/build/eval/qrels.txt search/build/eval/run.txt nDCG@10 RR R@10`. The means should agree to four places, with two exceptions:
  - A query with nothing relevant has no rows in `qrels.txt`, so `ir_measures` drops it, while `Evaluation` scores it 0. Leave those queries out of the cross-check.
  - For any other gap, check first how each tool counts queries with no results.
- [ ] Commit.

### Task 7: Compare two runs (Michael)

**Files:** `Comparison.java`; test `ComparisonTest.java`.

**Produces:** `static double pValue(double[] base, double[] candidate, int iterations, long seed)` (two-sided paired randomisation test, p = (count + 1) / (iterations + 1)) and `static String report(List<QueryScore> base, List<QueryScore> candidate)`: per category and variant, the change in mean, wins, losses, p, and the ten worst losses.

- [ ] Write failing tests: identical arrays give 1.0; ten differences of 1.0, with 10,000 iterations and a fixed seed, give p < 0.01 (the exact two-sided value is 2/1024, about 0.002); different query ids throw `IllegalArgumentException`; a run compared with itself has no wins or losses.
- [ ] Implement, pass, commit.
- [ ] Record the baseline numbers in `NOTES.md`. **Done:** plan 2 (Lucene, aliases, fuzzy) has something to beat.
