# Notes: Pair Sum - Sorted

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

### 2026-11-29: do you have access to [the ByteByteGo lesson and exercise pages for this problem]... not sure you can just access my chrome session that I am logged into and create a template for each challenge given the content here and making it our own

Claude cannot use his Chrome session here: no browser tools are connected. The three pages he linked (the chapter introduction, the lesson and the exercise) are readable without a login, so Claude read those. The page in this folder was then drafted by Claude from that reading, in new wording with a new example and a new list of test cases. It is a draft for Michael to correct, not his own words yet. "What went wrong first" is left empty because only he knows.

### 2026-11-29: can you not use my chrome active session to take screenshots or download the html to turn it into content?

Not in the session he asked in: the Claude in Chrome tools were not connected, so Claude had no way to reach his browser. Two ways round it. He can connect the extension (run `/chrome` in Claude Code with Chrome open and the extension installed) and Claude then reads the lesson pages in his logged-in session. Or he saves each lesson page from Chrome into a folder outside the repo and Claude reads the files. Either way the saved pages and screenshots stay out of this public repo; only the rewritten page goes in.

Follow-up, same day: he ran `/chrome`. The first try failed with "Browser extension is not connected", although the tools had loaded on Claude's side; the extension itself had to be connected in Chrome. On the second try it worked. Claude opened the five login-only lessons (Shift Zeros to the End, Next Lexicographical Sequence, Pair Sum - Unsorted, Verify Sudoku Board, Zero Striping) in a tab of its own, read the text, closed the tab and saved nothing. All five drafts already used the course's approach; what each gained from its lesson is listed in that problem's notes. No screenshots were taken, so the course's diagrams were not seen.

### 2026-11-29: did you also get my code examples too?

Not on the first pass: Claude had read the five lesson pages only, and the code on those is the course's reference solution, not his. His own code is in the editor on each exercise page (`/exercises/coding-patterns/<chapter>/<problem>`), saved by the site, with a Submissions tab beside the question. Claude then read all nine, in Java. Reading the editor's text through a script did not work, because the browser tool blanks any line that looks like `name = value`, which is most assignments. What worked was making the editor fill the window with a small font and taking one screenshot per problem (two for the two longest). Nothing was saved and nothing is in the repo yet: the code has only been read. Bringing it in means choosing a class and method shape that fits this build, so that waits for him.

Two things the read turned up. The Submissions tab for this problem shows accepted runs on 18 November 2026 and one on 22 August 2026, with failed runs between; the page's "Solved" line gives the assigned date of 17 November. And the Shift Zeros to the End editor has a two-pointer method whose loop never runs (see that problem's notes).
Follow-up, same day: asked how to bring the code in, he chose to keep it as he wrote it: the course's signatures (`ArrayList<Integer>`, `pair_sum_sorted`) and the brute-force methods, with only the package and class name changed. Two things the build changed beyond that, in all nine classes. Spotless reformatted the code to Google style (two-space indent, spaces after `for` and `if`) and removed the unused imports. And `VerifySudokuBoard` got one `@SuppressWarnings({"rawtypes", "unchecked"})` on its method, because `new HashSet[3][3]` is a warning and warnings fail the build. No logic was touched. Unused private methods are not a compiler warning, so the brute-force methods stayed. Claude wrote the tests from each page's table of cases.

### 2026-11-29: can you fill in the what went wrong first

Only partly, and Claude said so: what went wrong in his head is his to say. What Claude could do was read the record. Each exercise page has a Submissions tab, and opening a run shows the code that was submitted. Claude read every run for all nine problems and compared each with the one before it. Five problems had failed runs (Pair Sum - Sorted 7, Triplet Sum 1, Pair Sum - Unsorted 7, Verify Sudoku Board 2, Zero Striping 1); three had a single accepted run; Shift Zeros to the End had two accepted runs of the same code. Each page's "What went wrong first" now tells that story and says where it came from. The site does not show the failing case, so the reasons are read from the code. Nothing was run or submitted on the site, and no course text was copied.

The read also gave the real dates. The Submissions tab shows the nine problems accepted on 18, 19, 20, 21, 22, 23, 24, 27 and 28 November 2026, not the assigned 17 to 27 November that the pages' "Solved" lines and the weekday plan carry. Left as they are until Michael says which to keep.

Follow-up, same day: "switch to the dates the submissions tab shows". The nine "Solved" lines and the ticks on W001 to W009 now carry the recorded dates. For this problem that is 18 November 2026; the page also mentions the earlier accepted run of 22 August 2026.

## Loose ends

- Michael's solution was brought in on 2026-11-29 as `PairSumSorted.java`, as he wrote it on the course's site, and `PairSumSortedTest` replaced the placeholder. What the build changed is in the Pair Sum - Sorted notes.
- Michael to read Claude's draft of the page and put it in his own words.
- No two-pointers topic article exists yet to link under "Topics used".

<!-- Things still not understood, claims not yet verified, ideas for the article. -->
