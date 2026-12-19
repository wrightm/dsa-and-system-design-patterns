# Working rules for Claude sessions in this repo

This is a public learning repo. Each topic has working Java code, tests and an article that other people learn from. Michael picks topics up in whatever order he meets them, so never assume an earlier topic has been written.

## Capture every question

Michael's questions are raw material for the articles. This is the most important rule here.

- When he asks a question about a topic, append it to that topic's `NOTES.md` under "Questions", dated (`### YYYY-MM-DD: question`), in his words, followed by the answer or example that actually resolved it. Do this in the same turn as answering.
- If the topic has no folder yet, append to `docs/question-inbox.md` under a heading for the topic. When the topic is scaffolded, move its entries into the new `NOTES.md`.
- Log follow-ups and wrong turns too. A misunderstanding that took three attempts to clear is worth more to a reader than a clean answer.
- Never invent a question and present it as his. If you seed an article with questions he did not ask, say so in `NOTES.md`.

## The plan

- `docs/roadmap.md` is the overview. `docs/weekday-plan.md` is Monday to Friday in this repo: two hours a day, where `W` items are coding practice (one hour) and `L` items are learning and blog (one hour). `docs/weekend-plan.md` is Saturday and Sunday: `P` items, search and open source only. There are no dates. Each hour takes the first unticked item of its list unless Michael says otherwise.
- Every weekday has at least one coding problem: the practice hour is a Problem or Redo item. A stage A `L` topic is not started before practice has finished its chapter; while it waits, the hour goes on the article in hand or on a second problem.
- The two plans are separate but each has a section on where it meets the other. Before building a structure in one, check that section: if the other plan has built it, reuse and link it, and keep both sections current when either plan changes.
- Weekend work goes upstream to Apache Lucene and OpenSearch, and both have rules on AI assistance (linked in `docs/weekend-plan.md`). Michael writes everything that is posted upstream: code, tests, pull request descriptions, comments and replies. Explain code, help him find and size issues, and review his work locally. Never write text for him to post upstream, and never open an upstream pull request or comment yourself. Before he starts an issue named in the plan, check it is still open and unclaimed.
- The `search` module holds the weekend's notes (`search/notes/`, one file per project and one per pull request reviewed in `search/notes/reviews/`, in his words) and its Build topics: small, simplified versions of parts of Lucene, OpenSearch, Vespa and others, listed in `topics/search.md`. Write them from an understanding of the idea, never by copying the project's code, and link the original at a pinned tag.
- A weekend change or review comes after the topic it draws on has been read, built small in `search/` and written up; the rules are in `docs/weekend-plan.md` under "How the list works" and "Reviewing". He reviews only inside topics he has built, and writes his notes before his comment. From the first Build item on, one weekend item in four is a Review; keep that true when adding, repeating or swapping an item.
- Michael writes the code for topic and problem items; walk him through it and do not hand him a finished implementation unasked.
- When an item is finished, tick it and add the day, like `- [x] W001 ... (done 2026-11-30)`, in the same turn. Never tick an item that was not done.
- `python3 scripts/progress.py` prints the pace and the projected finish of each stage. Run it when he asks where things stand and at the end of each stage, and report its numbers, not an estimate of your own.

## Writing or revising an article

- Read the topic's `NOTES.md` first and build the "Questions that came up" section from it.
- Follow `templates/ARTICLE.md` and the standard in `CONTRIBUTING.md`. The hash map article is the reference.
- Each article needs an angle of its own: start from the approach that fails, read real source code, and answer the real questions. Do not restate what a standard tutorial says.
- Verify before you write. Open the library source at a pinned tag and check every constant, line number and behaviour you quote. Anything not checked goes in `NOTES.md` under "Loose ends", not in the article.
- Every behavioural claim points at a test in this repo. Every performance number comes from a JMH run recorded in the notes.
- Plain language, British spelling, standard Markdown, Mermaid for diagrams. No GitHub-only alert syntax (the site build does not render it).

## Diagrams

- Before drawing a diagram of a system, a library or a request, use the `architecture-diagrams` skill (`.claude/skills/architecture-diagrams/SKILL.md`). It has the rules and a template for each type.
- One level per diagram, named in its title: Context, Containers, Components, Code, Sequence or States. Every box has a kind and says what it runs on, every arrow has a label, and there are nine boxes at most, a frame counting as one.
- Each diagram has a sentence before it saying what to look for, and a `**Key:**` and an `**In words:**` text version after it.
- A diagram drawn from reading source says so and links the source at a pinned tag. Never present a hand-drawn diagram as recorded behaviour.
- `python3 scripts/check-diagrams.py` must pass. It cannot see a mixed level or a wrong label, so read the diagram against the skill's checklist as well.

## Animations

- An animation only ever shows state recorded from the real implementation. Traces come from a scenario test using `learn.trace` (the hash map's `HashMapScenarios` is the reference) and stills from `pnpm stills`. Never hand-draw an animation or hand-edit a `.trace.json` or its `.svg`.
- Whenever an implementation, its scenario or its snippet in the article changes, regenerate with `./gradlew test -Ptraces.update`, then `pnpm stills` from `site/`, and commit the trace and still together. A stale trace fails `./gradlew build`; a stale still fails `pnpm test` in `site/`.
- The steps are in `CONTRIBUTING.md` under "Adding an animation".

## Starting and finishing a topic

- Start with `scripts/new-topic.sh <module> <slug> "Title"`. Add the topic to `topics/` if it is missing.
- A topic is not done, and its article is not `status: published`, until: `./gradlew build` passes, `python3 scripts/check-links.py`, `python3 scripts/check-diagrams.py` and `python3 scripts/check-docs.py` pass, `pnpm verify` passes from `site/`, and every template section is filled.
- On publishing: set `status`, `date`, `summary` and the next `series` number in the front matter; tick the catalogue entry and link it to the article; add a row to the table in the root `README.md`; draft `blog/linkedin/NNN-<slug>.md`. If the article has an animation, the post can carry a video rendered from the same trace with `pnpm video`, saved under `blog/linkedin/media/` (see `blog/linkedin/README.md`). Like the text, it is never posted without Michael's approval.
- When a challenge solution in `challenges/` uses a topic, link it from that article's "Seen in" line, and link the article from the solution.

## Build

- `./gradlew build` compiles with warnings as errors, runs tests and checks formatting. Run `./gradlew spotlessApply` before it.
- Java 25 through the Gradle toolchain. Versions live in `gradle/libs.versions.toml`. JUnit stays on 5.x while jqwik depends on JUnit Platform 1.x.
- Shared build logic is in `buildSrc/src/main/kotlin/learn.java-conventions.gradle.kts`.
- A topic that needs heavy dependencies (Spring, Kafka, Testcontainers) becomes its own nested subproject so the dependency does not leak into the rest of its module.
- The `trace` module records the steps behind the animations. `./gradlew build` includes it and the freshness tests that compare committed traces with what the code records now.
- The website is a Next.js static export in `site/`, built with Node 22.13 or later and pnpm 10 (the exact version is `packageManager` in `site/package.json`). It needs no JDK. From `site/`: `pnpm install`, then `pnpm verify`, which runs `pnpm collect`, `pnpm typecheck`, `pnpm test:coverage`, `pnpm build`, the Playwright smoke tests and `pnpm mutation:full` (every mutant) in that order and stops at the first failure. `pnpm test` is the fast unit run while working, and `pnpm serve` previews the build. Dependency versions in `site/package.json` are exact, and `pnpm-lock.yaml` is committed.

## Testing the site

The site's tests are a gate, not a report. These hold for every change under `site/`, however small.

- Write the test first. Watch it fail for the reason you expect, then make it pass.
- Unit coverage stays at 100% for statements, branches, functions and lines. `vitest.config.ts` measures every source file its globs name, whether or not a test imports it, and `test-gates.test.ts` fails on any source file that the coverage globs or Stryker's `mutate` globs miss without a recorded reason, so a new untested file fails. Reach it with tests of real behaviour: move logic out of framework wiring into a function you can test, and keep the wiring thin.
- The mutation score stays at the threshold in `stryker.config.mjs`, which is 100. A surviving mutant is behaviour nothing checks: kill it with a stronger test, not by loosening the threshold. `pnpm mutation` is incremental and is for iteration only: it can reuse a stale result and be wrong in either direction. `pnpm verify` and CI run every mutant, and theirs are the results that count.
- Every built page has a smoke test. `e2e/pages.spec.ts` finds them in `out/`, so a new page is covered by building it. Every new interactive feature also gets a targeted Playwright test of its own in `e2e/smoke.spec.ts`.
- Exclusions and disables are the exception, and each one carries its reason where it is made: a coverage exclusion in `vitest.config.ts` only for a file that cannot run under Vitest and that the build or Playwright exercises; `/* v8 ignore */` only for a branch that cannot be reached; `// Stryker disable next-line <mutator>: <reason>` only for a mutant that is equivalent. Never add one without telling Michael, naming the file and the reason.
- Test output stays clean: no warnings, no stray logging, no React `act` notices.
- A change is not done until `pnpm verify` passes. Report the real numbers from that run (tests passed, coverage, mutants killed out of the total, smoke tests passed and pages covered), never a summary from memory.

## Testing the scripts

- Every script in `scripts/` has a test file in `scripts/tests/`, and `test_gates.py` fails when one is missing. Write the test first.
- From the repo root: `pipx run coverage==7.17.5 run -m unittest discover -s scripts/tests`, then `pipx run coverage==7.17.5 report`. The report fails below 100% of lines and branches for the Python scripts (`.coveragerc`). CI runs both in `java build`.
- Coverage is not measured for `new-topic.sh`. Its tests take every branch by hand, so a new branch in it needs a new test. Say so when reporting; do not call it measured.
- No `# pragma: no cover` in a script without telling Michael, naming the line and the reason.

## Keeping the guides accurate

`README.md`, `CONTRIBUTING.md`, `CLAUDE.md` and each module's `README.md` are part of every change, not a follow-up.

- Before opening or updating a pull request, read the diff and ask of each guide: does anything it says about these files, commands, gates, versions or settings still hold? Fix it in the same pull request and say what you updated in the description.
- `python3 scripts/check-docs.py` checks what a script can: module and article tables, catalogue index, `pnpm` commands, the `pnpm verify` steps, named paths, pinned versions, the gates the workflows run, and the weekend plan (the roadmap's item counts and weekend total, and one review in four). It runs in CI beside `scripts/check-links.py` and `scripts/check-diagrams.py`. Run all three before pushing.
- When you add something a guide describes that the script could check but does not, add the check to `scripts/check-docs.py` in the same pull request.
- The script cannot read prose. A passing check is not evidence the guides are accurate; reading them against the diff is.

## Pull requests and `main`

- `main` is protected: no direct pushes, no force pushes. Work on a branch and open a pull request. The required checks are `java build`, `site build`, `mutation` and `traces`.
- Merging into `main` deploys the website, and the `smoke-live` job then tests the live site. Only merge when asked.
- A pull request from a branch of this repository gets a preview of the site on Cloudflare Pages (the `preview` job, linked from the pull request as "View deployment"). It is for a person to look at and is not a required check; never put a token for it anywhere but the repository's secrets.
- Merged branches are deleted automatically. Actions in `.github/workflows/` are pinned to commit hashes with the version in a comment; Dependabot (`.github/dependabot.yml`) keeps them, Gradle and the site's packages current.

## Publishing outside the repo

- Nothing is posted to LinkedIn, or anywhere else outside GitHub, without Michael approving the exact text first.
