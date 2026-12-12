# Question inbox

Questions about topics that do not have a folder yet. When a topic is scaffolded with `scripts/new-topic.sh`, its questions move from here into that topic's `NOTES.md`.

<!-- Format:
## Topic name (catalogue file)
### YYYY-MM-DD: the question
What resolved it, if anything yet.
-->

## The site itself (no catalogue topic; logged by Claude here because there is no topic folder for it)

### 2026-11-27: what is the test coverage of the site and also what is the fill structure

("fill structure" read as "file structure".)

Coverage, measured on commit 09d2b4d with `vitest run --coverage` (v8 provider, installed temporarily and not committed): 73.95% statements, 71.24% branches, 73.05% functions, 74.94% lines, from 117 unit tests in 15 files. The logic is well covered (`lib/content` 95%, `lib/render/hash-table` 99%, `Player.tsx` 94%, `remark-animations.ts` 98%). The files at 0% are the Next.js wiring (`app/`, `source.config.ts`, `mdx-components.tsx`), `Animation.tsx`, `HashTablePlayer.tsx`, `Mermaid.tsx`, the search dialog and the scripts. Those run only in the real build and in the 17 Playwright smoke tests, which this number does not count.

File structure: `app/` routes, `components/` React components, `lib/` logic (content loader, trace types, player reducer, renderers), `remotion/` video, `scripts/` command-line entry points, `e2e/` Playwright, `content-src/` home and about text, `test/fixtures/` a small fake repo.

### 2026-11-27: can we make sure we have 100% unitest and mutation tests for the site and smoke tests on each page can we make sure the agents always follow that and its part of the verification

Being done on the `interactive-site` branch: coverage thresholds at 100% enforced by Vitest, mutation testing with StrykerJS, a Playwright smoke test generated from every built page, one `pnpm verify` command, the rule written into `CLAUDE.md` and `CONTRIBUTING.md`, and the `site` workflow failing when any of them drops. The outcome and any exclusions are recorded in the commit and the pull request.

## Machine learning and AI (no catalogue file yet)

### 2026-11-27: I am wanting to also focus on ML and AI algorithms what are your thoughts of having this in this repo and where?

Claude's recommendation, not yet decided by Michael: keep it in this repo as a new top-level module `machine-learning/` with its own catalogue file `topics/machine-learning.md`, beside `algorithms/` and not inside it. Write the algorithms from scratch in plain Java, as everything else here is, and treat framework-heavy topics (training real models, LLM applications) as nested subprojects or leave them out. Reasons: the method here (start from the approach that fails, implement it, test it, record a trace, animate it) suits gradient descent, k-means, decision trees, backpropagation and attention very well, and the site, trace module and series are already built. Costs: the repo name no longer describes everything in it, and Java is not what ML practitioners use, so the articles teach how the algorithm works, not how to use PyTorch. Open question for Michael: which he means by "ML and AI" (classic algorithms and neural networks from scratch, or building with LLMs), since the second fits `system-design/` better.

Decided by Michael on 2026-11-27: "algorithms from scratch, create the machine-learning module". Module `machine-learning/` (package `learn.ml`) and `topics/machine-learning.md` created on branch `machine-learning-module`. The catalogue entries were drafted by Claude, not asked for one by one.

### 2026-11-27: did you add topics around neural networks and all the different algorithms and how to build an LLM

Mostly yes in the first draft: a neural networks section (neuron to backpropagation, a small autodiff engine, convolutional and recurrent networks) and a language models section ending in "A small GPT, trained on a small text". Gaps Claude found on re-reading and then added: preparing training data, the training loop and perplexity, causal masking, loading GPT-2 weights, fine-tuning, instruction tuning, encoder and decoder variants, plus VAEs, GANs, diffusion models and graph neural networks.

## Repository and CI (not a topic)

### 2026-11-28: can you check the repo on github and make sure it is setup correctly follow best practices and also its deployed to github pages and we can run the smoke tests against it. is that built into the ci / cd?

It was not built in. CI ran the Playwright smoke tests against a local server on the built `out/` folder and then deployed; nothing tested the deployed site. Fixed by letting `playwright.config.ts` take a `SMOKE_ORIGIN` and adding a `smoke-live` job that runs the same tests against GitHub Pages after each deploy. The settings check found Pages, HTTPS, secret scanning and the read-only workflow token already right; Dependabot alerts and security updates, private vulnerability reporting and delete-branch-on-merge were off and were switched on.

### 2026-11-28: can we make sure the README.md, CONTRIBUTING.md and other documents are updated and kept accurate on every PR as well I would like the agent to maintain that and CI checks /validations

Three parts. `scripts/check-docs.py` runs in CI and fails when a guide disagrees with the repo on something a script can check (module table, published articles, catalogue index, `pnpm` commands, the `pnpm verify` steps, named paths, pinned versions). `CLAUDE.md` gained "Keeping the guides accurate", which makes reading the guides against the diff part of every pull request for an agent. The pull request template asks the same of a person. The script cannot judge prose, so the rule says a passing check is not evidence on its own.

### 2026-11-28: SMOKE_ORIGIN: https://wrightm.github.io is not the right site, which is not part of this repo and an old site

The value is right, though it reads as wrong. `wrightm.github.io` is the host GitHub Pages gives every repository of the account: the root of it is the old personal site (a separate repository), and this repo is served under `/dsa-and-system-design-patterns/` on the same host. `SMOKE_ORIGIN` holds the origin only, and `playwright.config.ts` appends the base path from `lib/site-path.ts`, so the tests open `https://wrightm.github.io/dsa-and-system-design-patterns/`. Checked: the root's title is "Michael Wright" and the base path's is "DSA and system design patterns in Java", and the 48 tests that passed look for this site's pages, which the old site does not have. A comment beside the variable in `site.yml` now says so.

### 2026-11-28: where does wrightm.github.io live on github and how do I change this site?

In a separate repository, `wrightm/wrightm.github.io`. A repository with that exact name is the account's "user site" and is served at the root of the host. Its source is a create-react-app project on the `dev` branch; Pages serves the `master` branch, which holds only the built output, and `npm run deploy` builds and pushes to it with the `gh-pages` package. Nothing deploys automatically, and the toolchain dates from about 2017.

### 2026-11-28: (screenshot of the old site's "404 - Not Found" at /dsa-and-system-design-patterns/)

Wrong turn worth keeping: the new site was deployed correctly, yet the browser showed the old site's 404. The old site installs a service worker at the root of the host, and that worker answers every page navigation under the host with its own cached `index.html`, so the old React app loaded and did not recognise the path. Only browsers that had visited the old site were affected, which is why `curl` and Playwright (a fresh browser) saw the new site. Unregistering the worker in DevTools fixed it for that browser. The lasting fix is in the other repository: replace `service-worker.js` with one that unregisters itself. Not done yet; Michael plans to rewrite that site.

### 2026-11-28: So how does this work and how did we get a micro frontend

It is not a micro frontend. GitHub Pages gives an account one host; the repository named `<user>.github.io` is served at `/` and every other repository with Pages on is served at `/<repo>/`. GitHub routes by the first path segment, and each repository builds and deploys alone. A micro frontend has a shell composing separately built pieces into one application; here there is no shell, and a link between the two is a full page load. What the two do share is the origin (scheme and host), so service workers, `localStorage`, cookies and caches are common to both. A custom domain for this repository would give it an origin of its own.

### 2026-11-28: with the design system and OO design I would like to code a little mini project and cover the main algorithmic points, libraries and open source systems, cloud etc that we can dive into or link to existing first principles I have already went over what do you think of that idea and how could it work?

Claude's answer: a good idea, because an interview design is only convincing when its hard part has been built once, and it fits how this repo already works (start from the version that fails, read real source). The risk is size: one hour a day cannot carry 25 full projects. Proposed shape, the same for every chapter, in five or six sittings:

1. Work the design cold in 45 minutes.
2. Read the chapter, compare, and name the one or two hard parts.
3. Mini project (two sittings): a single-process slice in `system-design/` or `oo-design/` that runs the hard part end to end, starting from the version that fails. It imports the structures already built in the earlier stage (heap, trie, hash ring) instead of rebuilding them, and the article links back to their articles.
4. The real thing: read how one open-source system solves the same part at a pinned tag (for example Redis for rate limiting, Kafka for the log, Cassandra for the hash ring), and note which library a team would actually use.
5. Cloud: a short table of the managed services that fill each box of the design, checked against their documentation. No cloud account and no spend; where running a real dependency teaches something, use a container in a nested subproject.

Limits suggested: the mini project is one process and in memory unless the chapter is about storage or the network; full treatment for about ten chapters and the lighter four-sitting version for the rest. Michael's choice, the same day: "two tiers with your shortlist, update the plan". In `docs/weekday-plan.md` the full chapters are rate limiter, consistent hashing, key-value store, unique ID generator, URL shortener, search autocomplete, news feed, message queue, gaming leaderboard and payment system.

## Weekend plan: search and open source

### 2026-11-28: (on building his own engine to learn from first principles) yes I think that would be great just to learn through first principles but perhaps we can achieve that through the weekday plan?

Context: Michael's answers the same day on what the weekend is for. In his words: "understanding search deeply with contribution and becoming a recognised Lucene and OpenSearch contributor"; "visible merged pull requests matter more as long as I am learning the idea would be I am building things for production and the topics I learn as I build"; projects are "Lucene and OpenSearch and plugins for OpenSearch", with Tantivy, Vespa and a vector library to be researched "to understand the value of contributing there"; areas are "All of it but I would say vectors and hybrid and distributed search if I had to choose with AI search (ai summary, ai mode), personalisation, learning to rank"; time is "4 hours during the weekend".

Claude's answer: yes, in part. The search structures that are small enough for an hour a day (inverted index, posting-list compression, BM25, WAND, HNSW, product quantisation, rank fusion) fit the weekday learning list as topics with articles, and the weekend then reads the production version of each in Lucene. What does not fit a weekday hour is anything that needs a cluster or a large dataset; that stays at the weekend, done inside OpenSearch itself, not in a platform of his own. Where the search topics go in the weekday order is still open, because every one added pushes the interview stages back.

### 2026-11-28: (on where the search first-principles topics go) I think the search topics still come into the weekends when I need them. As an example I am new to search, Lucene, OpenSearch and need a crash course to understand the architecture topics at a high level and then more deeply as I tackle a problem.

Wrong turn worth keeping: Claude had proposed moving the small search structures (inverted index, BM25, HNSW, product quantisation) into the weekday learning list. Michael turned that down: "lets start again but lets not touch weekdays", and the topics stay at the weekend, learned when a problem needs them. He also restated the aim: "This overall goal is to be a search world class expert and be a lead maintainer on Lucene and OpenSearch and build my own plugins."

What came of it: `docs/weekend-plan.md` was rewritten the same day. It opens with a crash course (stage 0: what a search engine does, how Lucene stores an index and answers a query, vectors in Lucene, OpenSearch's cluster and the path of a request, plugins, how both projects are run), then each later item pairs a topic with the issue that needs it. His other answers that day: one rule for AI help on both projects (he writes everything that goes upstream; Claude explains, finds issues and reviews locally), "yes I am free to contribute", the 37-month platform plan is dropped, and FAISS is taken through `k-NN` with Tantivy and Vespa as reading only.

### 2026-11-29: for stage 1 what are the search topics we should have deep knowledge about to support these items should we review code, build a small example from scratch and write an article?

Claude's answer; Michael's decision follows it. The item numbers in this entry are the ones in use when he asked, before the plan was renumbered the same day. Five topics sit under the stage 1 items:

- HNSW and what `M` controls, and how graphs are merged when segments merge (P013, P014).
- Reciprocal rank fusion and tied scores, or late-interaction scoring and floating-point rounding, depending on which issue he takes (P015, P016).
- How a hybrid query runs: score normalisation and combination, and search pipelines (P017).
- Text in Java: code points, UTF-16 and surrogate pairs, and how a chunker splits (P018).
- Analysis and tokenisers, including CJK (P019, if he takes #2063).

Recommendation: read the real code for all five, which the Study items already ask for. Build from scratch only where the build is small and is the idea the issue turns on: HNSW (move P023 and P024 ahead of P013), rank fusion with score normalisation (one new item), and a chunker that respects code points (one new item). One article per build, not per topic read. That takes stage 1 from 10 items to about 14 and puts the first pull request about two weekends later.

Michael, the same day: "yes change the plan that way". The plan was changed with 15 items in stage 1, not 14: the HNSW article is an item of its own, and the two smaller builds carry their articles. Stage 2 drops to 15, so stages 0 to 2 are 42 items.

### 2026-11-29: (on reviewing upstream pull requests) also like to disucss when we review code. We will need to understand the PR and the implications and also the area of expertise it draws from. We need to have deep knowledge which I think requires small build and article on topic and build

Recorded in the weekend plan as the rule "Depth before a change or a review". Claude's proposal, which Michael agreed to in the next paragraph: the build and article are per topic, not per pull request, because a build and an article take a weekend and a review is meant to happen every weekend. So he reviews inside topics he has already built; a pull request on a topic he has not built is either left, or becomes the reason for the next Build item. Each review gets local notes first (what it changes, the topic it draws on, what it could break, what he ran), and he writes the comment himself.

Michael, the same day, on reviewing inside built topics and on making a review a counted item, about one in four: "yes to both and rework stage 2 the same way". Both are now in the weekend plan under "Reviewing". Stage 2 was reworked with builds of scalar quantisation, segments with a merge, k-means with product quantisation, and filtered vector search; the items left as read only say why. After a code review of the change the same day, stage 1 is 17 items with three reviews, stage 2 is 25 with four, and stages 0 to 2 are 54 items, twenty-seven weekends with none missed. That is about one review in six from the first build on, short of the one in four he agreed; settled under the next question.

### 2026-11-29: what does "Reaching one review in four means adding two or three more review items..." mean? Does this mean 1 in four of my tasks are PR reviews?

Claude's wording was unclear. Yes: "one in four" means that of every four weekend items, one is a review of someone else's open pull request, so about one review every two weekends. The list as written has seven reviews in stages 1 and 2. Claude first called that one in five and said two or three more would reach one in four; both figures were wrong. It is seven in the 41 items from the first build on, about one in six, and a strict one in four needs five more, because each review added also lengthens the list.

Michael, later the same day: "add the five review items to reach one in four". Added: 12 reviews in the 46 items from the first build on, and stages 0 to 2 are 59 items, 30 weekends with none missed. A code review of that change found three of the reviews fell outside what he would have built by then (a `k-NN` review open to product quantisation before it is built, an HNSW review steered to merging, and a `k-NN` HNSW review before FAISS is read); each was narrowed. The ratio is now a rule that `scripts/check-docs.py` checks, not a count written into the plan.

### 2026-11-29: To become a Lucene and Opensearch maintainer what does it take and before that what is each of the types of members and also how many does each project have also I am guessing we will cover this more in stage search when reviewing both projects

Read on 2026-11-29. Yes, P010 in stage 0 covers this from the projects' own pages.

Lucene (Apache): user, contributor, committer (write access; invited by the project management committee after sustained work), PMC member (a committer elected to the committee, which votes on releases and new committers), and the PMC chair. There is no role called maintainer; committer is the equivalent. The [who we are](https://lucene.apache.org/whoweare.html) page lists about 102 committers, about 66 of them also on the committee; the count was made by a tool reading the page and is approximate. No Lucene-specific written criteria were found.

OpenSearch: public (anyone), member (sustained activity plus one maintainer as sponsor; gives triage rights), maintainer (per repository; nominated by an existing maintainer, at least three votes in favour and no veto over a week), emeritus. Sources: the [contribution ladder](https://github.com/opensearch-project/technical-steering/blob/main/policies/CONTRIBUTION_LADDER.md) and [RESPONSIBILITIES.md](https://github.com/opensearch-project/technical-steering/blob/main/policies/RESPONSIBILITIES.md). Current maintainers counted from each `MAINTAINERS.md`: OpenSearch core 38, `neural-search` 17, `k-NN` 11.

### 2026-12-06: I have forked lucuene how can I make it easy to change to java 25 from the command line when I need it

Follow-up straight after: "or any version".

Asked while starting P001. Checked on his machine the same day: SDKMAN 5.19.0 is installed with Temurin 17.0.0, 17.0.15, Corretto 17.0.17 and, since 17 November, Temurin `25.0.5.1+2-tem`; `current` had been pointed at the 25 that evening, so new shells already start on 25.

The answer, all SDKMAN commands:

- `sdk use java <identifier>` changes the version for the shell it is typed in and nothing else.
- `sdk default java <identifier>` changes what every new shell starts with.
- `sdk current java` says which one is active; `sdk list java` shows what is installed and what can be installed, with the identifiers.
- For a project that always needs one version: `sdk env init` in its folder writes a `.sdkmanrc` holding the current version, and `sdk env` there switches to it. With `sdkman_auto_env=true` in `~/.sdkman/etc/config` (it is `false` on his machine) the switch happens on `cd` into the folder and is undone on leaving.

Not run: `sdk env` and the auto switch were described from SDKMAN's documentation as Claude remembers it, not tried here. This repo does not depend on the shell's Java: Gradle's toolchain fetches its own JDK 25.

### 2026-12-06: Can you put together a reading list of codebase, articles and general docs https://lucene.apache.org/ so I can get up to speed with the repo, high level architecture and concepts. Not sure if you have put this into the plan?

Asked with a change of mind in the same message: "I will use this repo to store learnings and the other repo and session just to execute PRs and look at code." (Before that he had asked for a prompt to work from in a session in the Lucene clone.)

It was not in the plan. P002 to P005 say what to study and what to do with the code, but name no pages or files to read. Claude wrote [the Lucene reading list](../search/notes/lucene-reading.md), six parts in the order of the Study items, and linked it from stage 0 of the weekend plan.

How it was checked: each source file against the `releases/lucene/10.6.0` tag in his clone; each of the 55 web links by requesting it. Two things came out of the checking. The 10.6.0 Javadoc was not on the site, so the Javadoc links go to 10.5.2. And `AI_POLICY.md` is not in the 10.6.0 tag, so that one link goes to `main`. The textbook's site and the nightly benchmark charts could not be reached and are named in the list without links. The descriptions of the articles are from Claude's memory, which the list says at its top.

### 2026-12-06: can you make sure all links are valid and fact checked. ./gradlew check has successfully ran. now what?

Asked about the reading list above, after Claude had said its article descriptions were from memory.

All 59 web links were requested again and answered. Then each description was checked against its source: the files and guides at the `releases/lucene/10.6.0` tag in his clone, and the articles by downloading and reading them. Eight entries were wrong or loose and were corrected:

- The near-real-time article was described as explaining why a reader sees documents before a commit. It says that in its opening and is otherwise a performance test.
- The finite state transducer article was described as "how the term dictionary finds a term". It is about what a transducer is and where Lucene could use one.
- The query parser was said to be what "the demo's search box" accepts. The demo has no search box: `SearchFiles` reads queries from a prompt.
- The "developer resources" page was described as where the work is discussed. It is where the source and nightly builds are; the mailing lists page is the other one.
- The Apache contributors page is about a first contribution. The path to committer is on a different page, the contributor ladder, now linked.
- `Lucene99HnswVectorsFormat` describes the graph files only. The vectors' own file is described in `Lucene99FlatVectorsFormat`, and the quantised format is a third class. All three are now listed.
- The merges article was written before `TieredMergePolicy` was the default, and the codec article counts 9 formats where the code now has 11. Both now say so, and every article has its year.
- The nightly benchmarks address that would not resolve earlier now answers, and is the one Lucene's own `CONTRIBUTING.md` links, so it is in the list.

Still not reachable: the textbook's own site. Its chapter titles were checked on the Internet Archive instead.

"Now what": P001 has two parts left, one test class run on its own and the `dev` list subscription. It is ticked when both are done.

### 2026-12-06: for 2. can you give me the steps to copy

"2" was the `dev` list subscription in P001. The steps: send an empty email to `dev-subscribe@lucene.apache.org` from the address that should receive the list, reply to the confirmation email that comes back, and wait for the welcome message. The address is from Lucene's mailing lists page; the confirm-then-welcome sequence is how Apache lists have worked in Claude's experience and was not checked on the day.

### 2026-12-06: how can i produce a filter so I can easily look up emails in gmail

A follow-up to the `dev` list subscription. The answer: in Gmail, create a filter whose "Has the words" is `list:dev.lucene.apache.org OR to:dev@lucene.apache.org`, and have it apply a label and skip the inbox, so the list is one click away and out of the way. The Gmail steps are from Claude's memory of its settings, not checked on the day, and the list id is assumed from the usual Apache form until a first message confirms it.

### 2026-12-06: ok I have recieved this email

He pasted the confirmation email from the list's manager program (not kept here: it carries his address and mail headers). It corrects two things Claude had said from memory. The list is moderated, so after the confirming reply the request goes to a moderator and the subscription is not immediate. And the program asks for one line or word of text in such messages so they are not treated as spam, so the reply should not be empty. The email also states that the list is archived in public for good and that posts cannot be removed.

### 2026-12-12: (on the six unread emails from the Lucene dev list) can you give me a summary of them

Three threads were the 10.6.1 patch release (the vote on RC2, the result, the announcement) and three were about JDK 28 (Oracle's quality outreach update, a JVM crash on the Lucene-11.x Jenkins job filed as JDK-8399802, and a value-types job fixed in apache/lucene#17152). Claude read the announcement and the Oracle update in full, and the two Jenkins threads from their previews only because they carry crash dumps.

### 2026-12-12: can you give me a little bit more detail on (the six 10.6.1 changes and Oracle's JDK 28 update) treating if I do not know what these classes or features are. please keep it short and simple.

Answered from the 10.6.1 section of `lucene/CHANGES.txt` on `upstream/main` and from the Oracle email. What each thing is, one line each:

- `MMapDirectory` reads index files by mapping them into memory. An "arena" owns a group of mappings and frees them together; the bug was that closing an old arena could drop the record of a newer one for the same group (#16931).
- A span query matches terms by position ("a near b"). A masked field lets a span query on one field pretend to be on another. If the field had no documents the query threw a `NullPointerException` (#17018).
- Doc values are a per-document column of values for sorting and range filters. GCD encoding stores each number divided by the common divisor of the column. Translating a range's bounds into that form overflowed a `long` (#16896).
- A sorted-set field holds several values per document, and `SortedSetSelector` picks one (minimum, maximum, middle) to sort by. `intoBitSet` is a bulk method that marks matching documents; it read the current document's values twice (#17107).
- Block join indexes child documents next to their parent. `ToParentBlockJoinSortField` sorts parents by a child's value; it got children with no value wrong in three ways (#17096).
- Hunspell is the spell-checker dictionary format Lucene uses for stemming. Loading a dictionary is faster (#17090).
- A value class (JEP 401) is a class whose objects have no identity, only their field values, so two with the same fields are the same thing to `==`. It is a preview feature in JDK 28: off unless asked for. With it on, `Integer`, `Double` and 28 other JDK classes become value classes, which can change how old code behaves; hence testing with it off and on.
- Primitive patterns (JEP 455) let `instanceof` and `switch` match on primitive types such as `int`. They were a preview since JDK 23 and JDK 28 removes them.

Not checked by Claude: the JEP texts themselves. The value class and primitive pattern lines are from the Oracle email and from memory.

### 2026-12-12: (on the table of 10.6.1 changes) could you add the impact of this being wrong from a system perspective and then also a client perspective using lucence features whats impacted there

Answered from the descriptions of the six pull requests, read with `gh pr view` on the day.

- #16931, `MMapDirectory` arenas. System: performance only, by the author's own statement. Nothing leaks; files of one segment may stop sharing an arena, so more arenas are created and closed. Client: no wrong results, at most slower opening and closing of index files.
- #17018, span query on a masked field. System: the search throws instead of returning. Client: anyone using `FieldMaskingSpanQuery` gets a failed request when the masked field has no documents in that index.
- #16896, GCD doc values range. System: silent wrong results, no error. It needs a column whose minimum is so low (the example is `Long.MIN_VALUE`) that subtracting it from the query bounds overflows. Client: a range query or filter on a numeric doc values field returns the wrong documents.
- #17107, `SortedSetSelector.intoBitSet`. System: a wrong value selected, or an `ArrayIndexOutOfBoundsException`. Found by a randomised nightly test with the SimpleText codec; the pull request does not say whether the default codec reaches it. Client: range queries over sorted-set doc values.
- #17096, `ToParentBlockJoinSortField`. System: wrong sort order, or a failure in string sorts. Introduced in 10.5.0 by #15727 and found when Solr tried to upgrade to 10.6.0. Client: sorting parent documents by a field of their children (nested documents).
- #17090, Hunspell. System: none, it was not a bug. Client: analysers that load a Hunspell dictionary start faster.

The point that came out of it: the two that return wrong answers without an error (#16896, and the wrong-value half of #17107 and #17096) are worse for a client than the ones that throw.
