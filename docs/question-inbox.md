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

### 2026-12-16: I would like to delete it and start again. Can we brainstorm some ideas together but I want it to be my main blog website ... For the website rebuild I want to brainstorm layout, styling, typography. I want this to look like a profesional interactive cutting edge website with world class UX and entertain the reader as the learn about me and the blog content.

(Logged on 2026-12-19 from the session transcript, not on the day. "It" is wrightm.github.io.) The old site is a create-react-app build with nothing worth keeping, so starting again is clean. This repo already has the hard machinery: animations recorded from real code, video rendered from the same recordings, and LinkedIn drafts. Before layout or type, the first question back was who lands on the site from a LinkedIn post and what they should think before they leave. Claude guessed the main reader was a working engineer and the second a peer or hiring leader; Michael's answer was "its the second", which puts him first on the homepage and makes the guide the evidence.

### 2026-12-16: This sit will be many different blogs on datastructures, algorithms, architecture, coding problems, distributed systems, ML and AI in general but we will start with the lucene definitive guide and then probably move on to opensearch definitive guide there after ... Can you also research site and a list for me to look at.

(Logged on 2026-12-19 from the transcript.) Many subjects over a long time makes the series the main unit of navigation. The list to look at included Bartosz Ciechanowski, Sam Rose, the PlanetScale B-trees piece, Red Blob Games, Alex Harri, Nanda, Maxime Heckel, Josh Comeau, the LLM visualisation at bbycroft.net, The Secret Lives of Data on Raft, and Mike McCandless's post visualising Lucene's segment merges.

### 2026-12-16: light, calm, click. I like Distill, Sam Rose styling and interactive examples and step by step brake down explaining each point what would you recommend and why?

(Logged on 2026-12-19 from the transcript.) Distill's page with Sam Rose's figures inside it: layout and typography from Distill, colour and click-through teaching from Sam Rose. The reasons: a peer or hiring leader should read "rigorous" before "fun"; the animations here are already a recorded sequence of steps, which is exactly the shape of a click-through figure with one caption per step; and if nothing moves until the reader presses, the page is calm by construction. Each figure colour keeps one meaning across the site, so a term that is orange in the sentence is orange in the diagram and the code.

### 2026-12-16: I think the home page can have the latest published guide and perhaps quick links to popular given the linkedIn popularity

(Logged on 2026-12-19 from the transcript.) Both fit, with a catch: a static site on GitHub Pages cannot know what is popular, and LinkedIn offers no feed of post numbers. So "popular" is a short list he picks by hand, hidden until it has an entry. His reply: "hand picked is fine".

### 2026-12-16: I like C as a start we need to discuss the tech stack and the animations, design system, etc

(Logged on 2026-12-19 from the transcript. C is the "Lab notebook" mockup of three.) It is really four projects, taken in order: the site, the pipeline from this repo, the Lucene guide, LinkedIn. Three ways to build were laid out: A, one site in the new repo with this repo feeding it; B, two sites, which means two players to keep in step; C, a fresh Astro stack, which throws away tested code when the figures need React anyway. He picked A.

### 2026-12-17: what about using something more emersive like three.js?

(While planning the rebuild of `wrightm.github.io`; "emersive" read as "immersive".)

Three.js (through React Three Fiber) only where the third dimension carries meaning: vectors in space, the layers of an HNSW graph, BKD and geo trees, loss surfaces, clusters. Loaded only on the pages that use it, inside the same figure frame as every other figure. Most structures (inverted index, skip list, segments) are flat and read better flat.

### 2026-12-17: what about D3.js, React Flow, Cytoscape.js, Three.js / R3F, Mafs? (he pasted a table of each with what it is best for, how it renders and how interactive it is)

- D3: use its maths and layout modules (scales, tree layout, shapes); React draws the result.
- Mafs: maths plots with draggable points, such as the BM25 curve. Free interaction is fine for maths because the browser can compute it.
- Three.js / R3F: as above.
- React Flow: skip. It is built for editors, brings its own look and has no layout of its own.
- Cytoscape: skip. It runs graph algorithms itself, which breaks the rule that a figure shows state recorded from the real code, and it draws to canvas, so no stills and poor accessibility.
- Graph layout comes from D3's tree layout or ELK.

Michael: "lets keep these libraires and when to use for reference as we build out guides and worked examples across many subjects". To go in the site design document. Versions not yet checked.

### 2026-12-17: before that lets discuss how we draw architectural diagrams to help explain system architecture, libraries, etc want to follow industry best practices and make sure these are clearly described to the reader

The C4 model (Context, Containers, Components, Code), with sequence diagrams for one request over time and state diagrams for the life of one thing. House rules: the title states the level and scope; one level per diagram; every arrow labelled with a verb and what travels; a key with fixed meanings for shapes; about nine boxes at most; the technology named in each box; a sentence before, and a text version after; drawn by hand and recorded from code labelled honestly. Two tiers: static Mermaid now, steppable walkthroughs built with the site's figure kit later.

### 2026-12-17: I like it can we build a rule or skill or both so agents best follow these

All three layers, on the `diagram-standards` branch: a "Diagrams" rule in `CLAUDE.md`, the skill `.claude/skills/architecture-diagrams/SKILL.md` with a template of each type, and `scripts/check-diagrams.py` in CI. The rule alone has no templates and nothing fails; the skill alone is only read when noticed; the check alone sees syntax, not a mixed level or a false label. Design note: `docs/superpowers/specs/2026-12-17-architecture-diagrams-design.md` on that branch.

### 2026-12-19: how will we capture the work that is still needed in Left out of the first build and No Play button on the page and anything else?

(Asked while reading the design doc for the new site.) In one file in the site repo, `docs/backlog.md`, created by the build plan's first task from a table now in the design doc under "Deferred work, and where it is kept". Each entry says what the item is, why it was deferred, what would trigger it and which later project owns it (pipeline, Lucene guide, LinkedIn, figures, site, or Michael). An item leaves only when it is built or he drops it, and a dropped one moves to a "Decided against" list. Anything deferred during the build is added in the same pull request.

### 2026-12-19: Library reference: which to use when is this worth a claude rule or skill or both? similar for how we eval / verify a change testing and checks etc

Both for the library reference, plus a check, as with the diagram standard. A short "Figures" rule in the site repo's `CLAUDE.md` (a library may work out positions, but may not run the algorithm or bring its own look); a test that fails when `package.json` gains a figure library that is not on an allowed list; and a `figures` skill holding the table and the steps for adding a drawing, written last because it describes the player. For verifying a change: a rule and checks, but no skill for now. The method is one command, `pnpm verify`, and the gates enforce it; a skill is worth adding only if agents keep getting a hard part wrong, such as killing a surviving mutant, and that is in the backlog with that trigger.

### 2026-12-19: can we disucss the test and verification strategy for the project and each task so we know its accurate

Asked of the new site's build plan (`docs/superpowers/plans/2026-12-19-site-build.md` in the site repo). Answer so far: the gates (unit tests, 100% coverage, mutation score 100, a smoke test per page, fresh stills) prove the code does what its tests say. They do not prove the page looks like the mockup, that the copied traces and Java file still match the learning repo, that ported tests were not dropped, that a test was really seen to fail first, or that the site works in Safari or with a screen reader; and CI does not run until the branch is pushed. Claude proposed a check for each gap and listed the plan's own unproven technical assumptions. Michael's decisions (2026-12-19): "I want all gaps addresses with the proposed", so all nine went into the plan, with the two mistakes fixed (every task ends on the full `pnpm verify`; no test marked to fix later) and a spike task, 2A, for the unproven assumptions. Asked whether he approves pushing the branch early and opening a draft pull request so CI checks every task: "yes I do". Asked whether there was a kind of "accurate" not covered: "No".

### 2026-12-19: what do you suggest that will increase the quality of the website and articles

Claude's suggestions, none in the plan until Michael picks: pin the article's GitHub links to the commit the traces were copied from; a canonical address, sitemap and article metadata; a page-weight budget; a British spelling check on content; a "spotted a mistake?" link on each article; a weekly check of outside links; and, for articles, a fresh-reader review and a captions-only read of each figure before publishing. His choice (2026-12-19): "I like all 8". Claude read that as all eight in this build, not the backlog, and put them in the plan (Tasks 12, 14, 15, 16, 17, 18A and 19).

### 2026-12-19: Should we /clear before we execute the plan can you provide the prompt when you are ready

Yes. The plan and the design doc carry every decision, and the session that wrote them had already been summarised once, so a fresh session reading the two files starts from better information than this one holds. Claude gave a prompt that names the plan, the decisions made today (nearest passing contrast colours, subagent-driven execution, the early push and draft pull request) and the open housekeeping.

### 2026-12-19: before you execute can we discuss what models we should use

Claude's recommendation, which Michael accepted ("I will go with your recommendations"), with one of Task 17's two readers on Sonnet so the second read is more independent, and the default moving from Sonnet to Opus if two Sonnet tasks need more than two fix rounds: the plan's tasks are prose with pinned values rather than finished code, and every task must reach 100% coverage and a 100 mutation score, so the cheapest model (Haiku) is a false saving almost everywhere: it takes more turns and more fix rounds. Sonnet as the default implementer and task reviewer; Opus for the tasks that need design judgement or cross several files (2, 2A, 7, 9, 10, 13, 14, 16, 17, 20) and for the reviews before each screenshot stop; Fable (the session's model) to coordinate and for the final whole-branch review; a stuck fix loop moves one model up. Haiku only for Task 1, which is deletions and a copied table.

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

### 2026-12-17: is it good pratice to run /code-review until no new issues are found?

(Asked after one review of pull request 29, the diagram check, found nine issues and all were fixed.)

Not as a rule. Run it again after a round of fixes that changed real logic, because fixes are new code nobody has reviewed; stop when a round finds nothing important, not when it finds nothing at all. A reviewer asked to find problems will nearly always find something, so "until nothing" has no natural end and the later rounds are mostly matters of taste. Two rounds is the usual shape: one on the change, one on the fixes if they were substantial. What a review keeps finding in the same place is better answered by a test or a simpler design than by another review.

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

### 2026-12-13: have we setup lucene with git clone --config core.autocrlf=false https://github.com/apache/lucene ... Not sure if this is applicable to me since on a mac also not sure what this option means

Asked at the start of P002. Checked on his clone: `git config --get-all core.autocrlf` returns nothing at any level (repository, user, system), and Git's default when it is unset is `false`. So his clone already behaves as that command asks and nothing needs changing.

What it means: Windows ends a line with two characters (carriage return and line feed, CRLF) and macOS and Linux with one (LF). `core.autocrlf=true` tells Git to rewrite LF to CRLF in the files it checks out, and back again on commit. Git for Windows offers to switch that on at install, which is why Lucene's instructions turn it off: rewritten line endings would make its source checks and tests see files that differ from what is in the repository. On a Mac nothing switches it on, so the flag changes nothing for him.

Not checked: which of Lucene's checks fails with CRLF files. That reason is Claude's understanding, not read from Lucene's guides.

### 2026-12-13: why would you use https://github.com/j178/prek over pre-commit?

Asked while reading Lucene's `CONTRIBUTING.md`, which says "Lucene uses prek for fast pre-commit validation". Both tools do the same job: run a list of small checks on the files about to be committed, from one configuration file. `pre-commit` is the original, written in Python. `prek` is a rewrite in Rust that reads the same configuration.

Seen in his clone (main, 2026-12-13): `.pre-commit-config.yml` uses two things only prek has, `repo: builtin` (checks such as trailing whitespace built into prek itself, so nothing is downloaded for them) and `priority:` (checks with the same priority run at the same time; the file's comment says 0 is for linters that do not change files, and fixers run one after another). `help/precommit.md` gives the commands: `uvx prek` for staged files, `uvx prek --all-files` for what CI runs, and `uv tool install prek` then `prek install --allow-missing-config` for a Git hook. CI runs `uv run prek --all-files --show-diff-on-failure`, pinned to prek 0.5.11 in `dev-tools/pyproject.toml`. `uv` is already installed on his machine; `prek` is not.

From Claude's memory of prek's own description, not checked on the day: it is one binary that needs no Python, it is faster, and it installs hook environments in parallel and through `uv`.

For him the choice is made: Lucene's configuration will not run under plain `pre-commit` because of the two prek-only features.

### 2026-12-13: what is uvx ?

Follow-up to the prek question. `uv` is a tool that installs Python packages and manages Python versions. `uvx` comes with it and is short for `uv tool run`: it runs a command-line tool that is published as a Python package without installing it for good. `uvx prek` fetches prek into a cache of its own the first time, runs it, and leaves nothing on his `PATH`; later runs reuse the cache. The other way is `uv tool install prek`, which keeps `prek` as a command he can type directly, and which a Git hook needs. The same idea as `npx` for Node packages and `pipx run` for Python, which this repo already uses for `coverage`.

### 2026-12-13: can you tell more about luceneutil its architecture, how to use it, when to use it and when not to use it and who maintains it and the cadence of releases etc

Read from GitHub on the day (`gh` against `mikemccand/luceneutil`: repository details, README, file tree, contributors, commits since 2025-12-01, open issues and pull requests, `ai-hints.md`) and from Lucene's `CONTRIBUTING.md` in his clone.

- What it is: the benchmark suite Lucene's `CONTRIBUTING.md` asks contributors to measure performance changes with, and the same suite that runs the [nightly benchmarks](https://benchmarks.mikemccandless.com/). Apache 2.0 licence, created 2015.
- Architecture: Python drives, Java measures. Python in `src/python/` (`benchUtil.py` and `competition.py` orchestrate; `localrun.py`, a copy of `example.py`, holds his comparison; `constants.py` with `localconstants.py` overrides) builds both Lucene checkouts, builds indexes, starts the JVMs, collects the numbers and compares them. Java in `src/main/perf/` (`Indexer.java`, `SearchPerfTest.java`, `TaskParser.java`, `NRTPerfTest.java` and others) runs against the Lucene jars and does the timed indexing and searching. Separate scripts for vectors (`knnPerfTest.py`), facets, geo and nightly runs.
- How a run works: two Lucene checkouts, baseline and candidate. Each runs 20 separate JVMs (`-iterations`), each JVM runs every query 20 times (`-warmups`), and the report gives each query type's change with its noise. Quick runs: `-iterations 5 -warmups 10`. `-source wikimedium10k` to check the set-up works, `-source wikimediumall` (33 million documents) for numbers worth trusting.
- Set-up cost: `initial_setup.py -download` fetches about 6 GB of compressed Wikipedia text and 13 GB of vectors. His disk had 20 GB free on the day (460 GB, 96% used), so the full download will not fit until space is freed. This matters for P011.
- When to use it: a change that claims to be faster or smaller, or could make something slower; the plan uses it in P011, P033, P034 and P040.
- When not to: correctness (Lucene's own tests do that); timing one method in isolation (Lucene has a JMH module, `lucene/benchmark-jmh`, beside the older `lucene/benchmark`); measuring OpenSearch or an application; drawing conclusions on a busy laptop or from the small corpus.
- Who maintains it: Mike McCandless's own repository on GitHub, not an Apache project. 1,830 of its commits are his; the next are Lucene committers (`jpountz` 239, `benwtrent` 48, `iverase` 38, `zhaih` 32, `rmuir` 26, `msokolov` 19), and an account named `claude` has 66. The last 40 merged pull requests came from 17 authors, most of them not committers. 178 open issues and 45 open pull requests. `ai-hints.md` is a CLAUDE.md with the project's code style.
- Releases: none. No releases and no tags; everyone runs `main`. Commits per month since December 2025 ranged from 1 (September 2026) to 56 (February 2026).

Not checked: the nightly benchmark site itself (not opened on the day), and which of the 17 recent pull request authors are committers beyond the logins above.

### 2026-12-13: who is Mike McCandless, who does he work for what is his title

Follow-up to the luceneutil question. Checked on the day:

- Apache roles, from `projects.apache.org/json/foundation/people.json` and Lucene's "Who we are" page: a member of the Apache Software Foundation, a Lucene committer and on the Lucene PMC; also on the Solr and Tika PMCs.
- GitHub profile (`mikemccand`): Michael McCandless, Lexington, MA, no company given.
- Employer: Amazon, on Amazon's customer-facing product search team, by the disclaimer on his blog ("I work at Amazon and the postings on this site are my own"). But the newest post on the blog is from 19 March 2021. An AWS Open Source Blog interview says he joined Amazon in 2017, and Amazon's product search moved fully onto Lucene in 2020.
- Co-author of *Lucene in Action*, second edition (Manning).

Not found: a job title, or anything newer than 2021 confirming he is still at Amazon. Claude did not look at LinkedIn.

### 2026-12-13: where is the gradle tidy task defined?

In `build-tools/build-infra/src/main/java/org/apache/lucene/gradle/plugins/misc/LuceneRootConfigurationPlugin.java`, which registers `tidy` for every project; `build-tools/build-infra/build.gradle` registers its own, and the root `tidy` depends on it. The task does nothing by itself: the Java formatter, Gradle script formatter, version catalogue formatter and EditorConfig lint plugins hook their work into it.

### 2026-12-13: have we setup help/IDEs.md vscode correct?

Not on the first check. The files in the repository (`.vscode/settings.json` and `extensions.json`) were in place, but on his machine: `./gradlew eclipse` had not been run, `JAVA_HOME` pointed to Java 17 where Lucene needs 25, EditorConfig was not installed, and Extension Pack for Java and Gradle for Java, which the repository lists as unwanted, were installed. `help/IDEs.md` does not mention the Java version or the extensions.

### 2026-12-13: can you walk me through how to do - Install EditorConfig. - Disable the two unwanted extensions for this workspace. - Run Java: Clean Java Language Server Workspace from the command palette. in vscode for this project?

1. Extensions view (`Cmd+Shift+X`), search `editorconfig.editorconfig`, Install.
2. On Extension Pack for Java and on Gradle for Java: gear icon, Disable (Workspace). Then check Language Support for Java by Red Hat is still enabled.
3. Open a `.java` file, then `Cmd+Shift+P`, `Java: Clean Java Language Server Workspace`, and confirm the reload and delete.

### 2026-12-13: Folder contains a Dev Container configuration file. Reopen folder to develop in a container (l

VS Code offering to run the project in Docker. It is optional and can be dismissed for a local set-up. In a container the local JDK and extension steps do not apply as written. What Lucene's configuration installs was not checked.

### 2026-12-13: can you recheck my vscodeetup

Working by the files and logs: the Eclipse project files were generated, the language server registered Java 25 and finished its build, EditorConfig was installed, and the unwanted extensions were disabled for the workspace. The editor itself was not checked. A terminal may still need `sdk use java` to switch to 25.

### 2026-12-13: (screenshots of Marketplace searches for "Debugger for Java" and "Test Runner for Java")

Both were already installed: greyed out with a gear means disabled, not missing. Gear, Enable (Workspace). Extension Pack for Java stays disabled, and none of the other results is needed.

### 2026-12-13: how do I run a test from vscode?

With Test Runner for Java enabled, open a test file (such as `TestDemo.java`), then use the green triangle in the margin, or the Testing view. Right-click the triangle to debug. VS Code uses the Eclipse classpath, not Gradle, so confirm a failure with `./gradlew -p lucene/core test --tests TestDemo`. Running a test from VS Code was not tried on his machine.

### 2026-12-13: why are Lucene tests are randomized is that best practice should I do that for all java systems I am building

Lucene has too many combinations to write by hand (codecs, merge policies, segment layouts, thread timing, locales, time zones, data), so each run picks a different mix, and the seed repeats a failure. It is good practice for some code, not a default for all:

- Worth it: large input spaces (parsers, serialisation, search, dates, money), rules that must always hold (`decode(encode(x))` equals `x`), a slow correct version to compare against, behaviour that depends on configuration or concurrency.
- Not worth it: wiring, CRUD, calls to other services, or where the expected answer means rewriting the code in the test.
- Costs: a failure may not be caused by the change in hand, a pass does not mean the same cases ran, and a failure without its seed is hard to reproduce.

For his own systems: example-based tests first, randomised ones where the list fits (jqwik is probably an easier start than Lucene's `randomizedtesting` set-up; check its licence and terms first), and a fixed regression test for each bug found.

### 2026-12-13: when would you need to create a patch

Rarely: open a pull request. A patch on an issue fits when he cannot or does not want to push a branch, is sharing a rough idea or a reproducing test, or is adding to someone else's work. `git diff main...HEAD > my-change.patch.txt` for committed work, `git diff HEAD > my-change.patch.txt` for uncommitted (new files need `git add` first). The `.patch.txt` name is what GitHub accepts. Update `main` from upstream first.

### 2026-12-13: can you summarise https://cwiki.apache.org/confluence/spaces/LUCENE/pages/119540885/DeveloperTips

Largely out of date (last updated 6 October 2020). It describes Ant and Ivy, `ant precommit`, Jira and patch files, and Java 5 to 8. Today: Gradle, `./gradlew tidy` and `./gradlew check`, GitHub issues and pull requests, Java 25 on `main`. Still good: discuss larger changes first, keep them focused, add tests that extend `LuceneTestCase`, document public APIs. Start from `CONTRIBUTING.md` and `help/`.

### 2026-12-13: any information on how we document architecture and technical decision making and why and how decisions are made and captured?

No decision records or design-proposal template were found in the Lucene checkout. The reasoning is in GitHub issues and pull requests, commit messages and the `dev` mailing list; `CHANGES.txt` and `MIGRATE.md` record what changed; `package-info.java`, Javadoc, `dev-docs/file-formats.md` and `lucene/backward-codecs/README.md` hold some design guidance. From general Apache practice, not checked in the repository: discussion is in public, most changes go ahead by consensus, bigger questions go to a vote, and a committer's `-1` on code needs a technical reason. `git log -S 'Name' --oneline` traces code to its pull request or issue. For his own systems: short decision records in the repository (context, decision, alternatives, consequences).

### 2026-12-13: wwhat are the all the docs on this project and their purpose

Asked in his Lucene clone, followed by a request to capture the answer in `search/notes` and the reading list. The answer is the [Lucene documentation map](../search/notes/lucene-docs.md), linked from the reading list.

### 2026-12-13: what does gradlew check do locally vs on CI/CD and what tools are used and whats the purpose of each

Checked on Lucene `main` with `./gradlew check --dry-run`, with and without `CI=true`, and by reading `.github/workflows/`. No checks were run.

- Both: compile, tests, google-java-format, ECJ lint, forbidden-apis, licence, jar checksum and lock file checks, generated file checksum checks, git-grep rules, Gradle script formatting.
- With `CI` set: Error Prone and the full documentation build are added. Locally, `-Pvalidation.errorprone=true` turns Error Prone on.
- EditorConfig lint (`eclint`) is skipped on his machine because `lucene.tool.eclint` is not set.
- GitHub Actions splits the work: a `prek` lint job (not part of `check`), `check -x test` on Java 25 and 27, and `test` on several operating systems with Error Prone off.

### 2026-12-13: whats the difference between google-java-format and Spotless and  ECJ lint and eclint. what is forbidden-apis ?

- google-java-format is a Java formatter. Spotless is a build plugin that runs formatters. In Lucene, Java goes through Lucene's own Gradle tasks around google-java-format, and Spotless handles only the Gradle scripts.
- The names ECJ lint and eclint are unrelated. ECJ is the Eclipse Compiler for Java, used here only to report warnings in Java code. eclint checks files against `.editorconfig` (indentation, line endings, charset, trailing whitespace).
- forbidden-apis is a checker that reads compiled classes and fails the build on calls to listed methods, such as ones that depend on the default locale, charset or time zone. Lucene's own lists are in `gradle/validation/forbidden-apis/`.

### 2026-12-13: is JUnit, randomizedtesting the whole testing tools for lucene?

No. JUnit 4 and randomizedtesting run most tests, but much of the value is Lucene's own `test-framework` module: `LuceneTestCase`, asserting and deliberately awkward codecs and search wrappers, mock and fault-injecting file systems and directories, mock analysers, and shared base tests for codec formats. Also JUnit 5 support (newer), JMH for micro-benchmarks, JaCoCo for coverage (`./gradlew coverage`), `beast` to repeat tests, and luceneutil for end-to-end performance.

### 2026-12-13: show me an example of an Asserting wrapper in Lucene

`AssertingScorer`, in `lucene/test-framework/src/java/org/apache/lucene/tests/search/`. It extends `Scorer`, holds the real one and delegates to it, asserting the contract around each call: `nextDoc` must move forwards and must not be called after `NO_MORE_DOCS`, `advance(target)` needs `target` beyond the current document and must not land before it, scores must not be NaN or negative. `AssertingWeight` applies it, so tests that search through `AssertingIndexSearcher` check these rules without asking for them.

### 2026-12-13: is beast like mutation testing and what is  distribution.tests and the smoke tester ?

- No. `beast` runs the same tests many times, each run with a new seed by default, to catch intermittent failures; the code is unchanged. Mutation testing deliberately changes the code to see whether a test fails. No mutation testing tool was found in Lucene's version catalogue.
- `lucene/distribution.tests` tests the assembled distribution, for example that Luke launches.
- The smoke tester, `dev-tools/scripts/smokeTestRelease.py`, checks a release candidate as a user would receive it: signatures and digests, jar metadata, Maven artifacts, the unpacked contents and the demo. CI builds a release and runs it nightly.

### 2026-12-13: what is Luke?

Lucene's desktop tool for looking inside an index: documents and stored fields, terms and their frequencies, running a query and seeing why a document scored as it did, trying an analyser on sample text, and checking the index. It is in `lucene/luke`; `./gradlew -p lucene/luke run` starts it. P003 uses it.

### 2026-12-13: can you give me a summary of this files

Asked with `help/git.md` open. It is a short list of external resources for learning Git, not a description of Lucene's Git workflow. For contributing, `CONTRIBUTING.md` covers cloning, pull requests and patches.

### 2026-12-13: can you summarise forbidden apis

`help/forbiddenApis.md`: the forbidden API checker runs as part of `check`. Signature files are in `gradle/validation/forbidden-apis`, chosen from each project's actual dependencies, so a rule for a library applies only where the library is used. The `help` file describes the groups.

### 2026-12-13: can you summarise the the banned-method rules and why they are there and what there purpose is and when you would add a new one

They turn past bugs and agreements into checks the build enforces. Themes: security (Java deserialisation, JNDI, defining classes), reproducible tests (unseeded random, wall clock, committed seeds), threads (vaguely named pools, `Thread.sleep`), hidden bugs (`Arrays.copyOf` padding with zeros), locale and charset, better APIs (NIO.2 over `File`), performance (`fma`), logging levels and test conventions. Add one when a risky API caused a bug that could recur, reviewers keep repeating a comment, or a safer replacement exists; not for style or anything that depends on context. Pick the narrowest folder, say what to use instead, run `check`, and mark justified exceptions with `@SuppressForbidden(reason = "...")`.

### 2026-12-13: whats the tooling that supports this is this a open source tool and practice?

The checker is forbidden-apis (`de.thetaphi:forbiddenapis`, https://github.com/policeman-tools/forbidden-apis), open source under Apache 2.0, by Uwe Schindler. It reads compiled bytecode and runs from Gradle, Maven, Ant or the command line. Banning risky APIs in the build is a common practice; related tools are Error Prone, ArchUnit and Checkstyle.

### 2026-12-13: show me how to add forbidden-apis to my dsa repo and also error pron, archunit and checkstyle... what about spotless and the other lint questions

Answered with snippets for `buildSrc` and the version catalogue; nothing was added to the build, and the snippets have not been run. Spotless with google-java-format is already set up, and `javac -Xlint:all -Werror` covers what ECJ lint would mostly add. Suggested order: forbidden-apis, Error Prone, then ArchUnit and Checkstyle only where there is a rule to enforce; `eclint` in CI for `.editorconfig`.

### 2026-12-13: can you go over each of these tools at a high level and explain their purpose, when to use them, when not to use them and if they overlap and alternative tools and approaches

By job: Spotless runs a formatter (google-java-format) for layout; javac `-Xlint` and ECJ warn about suspect code; Error Prone finds bug patterns; forbidden-apis bans named APIs; ArchUnit tests dependency and structure rules; Checkstyle enforces source conventions; eclint checks `.editorconfig`. Main overlaps: Error Prone with javac/ECJ, Checkstyle with the formatter, forbidden-apis with ArchUnit. Alternatives: PMD, SpotBugs, SonarQube, NullAway, Semgrep, OpenRewrite, Gradle or Java modules for boundaries. Give each job one owner and add a tool only for a problem you have.

### 2026-12-13: Checkstyle vs google-java-format

google-java-format rewrites the code into one layout with almost no options. Checkstyle only reports, against rules you choose, including things a formatter cannot fix such as naming, missing Javadoc, braces and `equals` without `hashCode`. Use the formatter for layout and add Checkstyle only for other conventions; turn off its layout rules so the two do not disagree.

### 2026-12-13: OpenRewrite what is this and buulk fixes

OpenRewrite is an automated refactoring tool: a recipe describes a change and it is applied across the whole codebase, keeping the existing formatting. A bulk fix is the same change made in many places at once, such as a JUnit 4 to 5 migration or a library upgrade. Preview with `rewriteDryRun`, apply with `rewriteRun`, then review the diff and run the tests. Check the licence of each recipe module.

### 2026-12-13: can you give me an overview of jmh and jvms

JMH is the Java Microbenchmark Harness, for timing small pieces of code fairly despite JIT compilation: it warms up, forks fresh JVMs and uses the results so they are not optimised away. In Lucene it lives in `lucene/benchmark-jmh` (`help/jmh.md`). "jvms" (`help/jvms.md`) is about running tests on a different Java from the one running Gradle, with `runtime.java.home` or `RUNTIME_JAVA_HOME`.

### 2026-12-13: how do I write a JMH benchmark?

Put a class under `benchmarks/src/jmh/java`. Mark the timed method `@Benchmark`, build inputs in a `@Setup` method on a `@State` class, vary sizes with `@Param`, and return the result (or pass it to a `Blackhole`) so it is not optimised away. Avoid constant inputs and your own loops. Run with `./gradlew :benchmarks:jmh -Pjmh.include=Name`, raise iterations and forks before trusting numbers, and record the JVM and machine.

### 2026-12-13: can you give me an overview of pblishing

Lucene's `help/publishing.md` covers three things: `mavenToLocal` puts the jars in `~/.m2` to try a local build in another project; `mavenToApacheSnapshots` and `mavenToApacheReleases` upload to Apache (CI or the release manager); `assembleRelease` collects the release files under `lucene/distribution/build/release`. Releases are PGP signed with `-Psign`.

### 2026-12-13: can you give me an overview of https://lucene.apache.org/core/ explain each feature what it is structured search, full-text search, faceting, nearest-neighbor search across high-dimensionality vectors, spell correction or query suggestions. when it matters, an example of usage of feature, and where it lives in the repo.

Lucene is a Java search library, not a server. Structured search filters on exact values and ranges (`lucene/core`, `document` and `search`); full-text search analyses text and ranks matches, BM25 by default (`core` `analysis`, `index`, `search`; `lucene/analysis`, `lucene/queryparser`); faceting counts matches per category (`lucene/facet`); nearest-neighbour search finds the closest vectors using HNSW (`core` `util/hnsw`, `search/Knn*Query`); spell correction and suggestions are in `lucene/suggest`.

### 2026-12-13: can you now do the same for the algorithms as well with a clear explanation of what it is with a enough ifnormation for someone new to search to understand with a clear example

Asked about the feature list on the Lucene Core page. The algorithms: inverted index; BM25 and the vector space model for ranking; skipping with block maximum scores (WAND, MaxScore); positions for phrase and proximity; FSTs for the term dictionary and suggesters; automata for wildcard and fuzzy; BKD trees for ranges; doc values for sorting and facets; HNSW for vectors; top-k merging; immutable segments and merging; block joins; delta and bit-packing compression in codecs.

Correction, 2026-12-21: the current terms index (`codecs/lucene103/blocktree` at `releases/lucene/10.6.1`) is a trie (`TrieBuilder`, `TrieReader`), not an FST. FSTs are still used by the suggesters, and older codecs in `backward-codecs/` used one as the terms index. See [the features note](../search/notes/lucene-features-and-algorithms.md).

### 2026-12-13: what does lucene not support feature wise from the domain of search as an example blending and hybrid search. Can you list all the topics and features and also altneratives and different thinking to the topics lucene also supports to understand research and alternative thinking

Hybrid search is partly supported: `BooleanQuery` mixes keyword and vector clauses and `TopDocs.rrf` fuses ranked lists. Mostly left to the application or a server: a network API and distributed sharding, embedding and reranker models, learning to rank, query understanding, personalisation and click learning, rich aggregations, and generated answers. Alternative thinking worth reading: DiskANN and IVF against HNSW, SPLADE and ColBERT against BM25, trigram and suffix-array indexes against word indexes, learned indexes.

### 2026-12-13: capture these algorithm and feature explanations in my search notes

and also can you make sure we have an exhaustive list of search topics lucene covers and does not cover and how opensearch fits in. I also want to research evaluation tools as well to measure result quality and what lucene uses here or opensearch or else where?

Written up in `search/notes/`: `lucene-features-and-algorithms.md`, `lucene-coverage.md` and `search-evaluation.md`. In short: OpenSearch is a distributed server whose shards are Lucene indexes; Lucene measures quality with the `benchmark` module's `quality` package and speed and vector recall with luceneutil; OpenSearch has the Search Relevance Workbench, a rank evaluation API and OpenSearch Benchmark; trec_eval is the reference elsewhere. Correction to an earlier answer: Lucene also has experimental score fusion (`LogOddsFusionQuery`).

### 2026-12-13: can you research vespa, informatio retirieval research and academia and industry latest and where search could evolve too.

Also really wanto to doo some deep research on evaluation frameworks fro search for comparing changes to lucene and open search and other tools. Can you then look at our learning plan in /Users/michaelwright/dsa-and-system-design-patterns project and /Users/michaelwright/dsa-and-system-design-patterns/search and reading list

Answered in a report outside this repository, `~/projects/search-research/reports/Search research and learning plan.md`. In short: the plan has no item that measures relevance, so add a metrics build and then a small BM25 index before P020; several planned issues (P018, P026, P046, part of P042) already have someone on them; judge every change for both speed and result quality, with repeated two-sided runs and a paired significance test. Much of the research was read only at abstract level.

### 2026-12-13: ok what is the plans next item to work through I have read through P001 lets check if I have anything left from it. I would like to sign up to more distribution lists be good to talk through these

The next weekend item is P002. P001 has nothing obviously left: the clone and fork are set up, he recorded on 6 December that `./gradlew check` passed, and `dev@` mail has arrived. Lists: `java-user@lucene.apache.org` is worth adding (subscribe by emailing `java-user-subscribe@lucene.apache.org`); `commits@`, `issues@` and `builds@` are very busy. OpenSearch has a forum and Slack but no mailing list I found; Vespa has a newsletter and Slack.

### 2026-12-13: can you walk me through  java-user@ and commits@ and also slack

Subscribe by sending an empty email to `java-user-subscribe@lucene.apache.org` and `commits-subscribe@lucene.apache.org`, then reply to each confirmation. In the 30 days to today the archive showed 2 emails on `java-user@` and 290 on `commits@`, so filter `commits@` out of the inbox. The ASF Slack needs a guest invitation from someone already in it, requested through the project's list; decisions are made on the lists, not on Slack. OpenSearch Slack is joined from opensearch.org/slack (two-factor authentication required); start with `#dev`, `#search` and `#lucene`.

### 2026-12-13: lets talk about domain model and how you translate that into search documents and relationships, nicknames, mispellings etc.

Asked while planning a sports betting catalogue search demo on open data and generated markets. Proposal, not yet agreed: model teams, players, venues, games, markets, selections, stats and news; index one flat document per thing, copying related names into it and linking by id, with fast-changing odds kept out of the index; put nicknames for people and teams in an alias field and expand betting jargon at query time; handle misspellings in layers (text clean-up, then fuzzy matching ranked below exact, then sound-alike matching if the test queries show a need).

### 2026-12-13: Lets start with how the real world is domain modelled and then how the sports betting models relate to that and vice versa.

Asked for a multi-sport search demo (competitions, seasons, teams, players, venues, rosters, stats, injuries, transfers, news, weather). Proposal, not yet agreed: in the real world, competitions nest and hold events; teams and people are participants; rosters are dated memberships; a participation (one competitor in one event) carries line-up, result and stats. A betting market is a question about something that will be recorded there, a selection is a possible answer, and settlement reads the recorded value. Lines, prices and market status exist only on the betting side.

### 2026-12-13: the catelog is changing all the time as sporting events evolve (scores, stats) both before, during and after the events.

A design constraint for the sports search demo. Proposal, not yet agreed: split data by how fast it changes. Names are indexed text; rosters, injuries and news are documents replaced by id; market status and event phase are values that must be current at query time; scores, stats and prices stay outside the index and are looked up by id. Changes become searchable when the reader is refreshed. The generated data should be a replayable stream of events, so that freshness can be measured alongside relevance.

### 2026-12-13: can we discuss different queries and what that means from a design perspective ... how it could evolve over time and how difficult that can be as it evolves

Different queries need different things: lookup needs text and aliases; filters need exact fields; "close games in the fourth quarter" needs fast-changing numbers in the index; "averaging over N games" needs values computed in advance; loosely worded news questions need vectors. A field that is only doc values can be updated in place (`IndexWriter.updateNumericDocValue`) and filtered with a slow range query, which is affordable when another filter such as `status:live` narrows the documents first. Adding a synonym is cheap; changing an analyser or the shape of a document means reindexing, so keep the event log as the source of truth and be able to rebuild the index beside the live one.

### 2026-12-13: can we go deeper into the different categories of queries and layering in ontop where lexical, semantic, ai summary and other techniques are needed ... how hard it gets, the build order and how we evaludate the search quality ... what is lucene and what lucene can't do ... ai assistants as well like ai mode

Layers: understand the query, route it, retrieve (words, meaning, filters, stats), merge, re-rank, then optionally summarise or converse. Lucene covers retrieval and merging; it does not create embeddings, understand intent, generate text, spread an index across machines or ingest a stream. An assistant should take every number from a lookup, cite what it says, say what time it is true as of, and not advise on bets. Judge each category with its own measure, and give every judged query a point in time, because the right answer changes during a game.

### 2026-12-13: we need to think about evaluation and incrementlly improving query understanding ... how to build a world class evaluation pipeline to guide improvements and know when and where to improve

Judge every layer separately (understanding, retrieval, ranking, live state, answers, latency) and trace every query. Put each failure down to the first stage that got it wrong. To find where to work, give one stage the correct answer, rerun, and see how much the result improves; weigh that against how much the queries matter and what the fix costs. Compare changes query by query, keep a held-out set, and turn each fixed failure into a test. Generated data gives exact answers for many query types; with no real users there are no click or A/B signals. Design draft: `search/notes/sports-search-design.md`.
