# Notes: Shift Zeros to the End

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

## Loose ends

- The page in this folder was drafted by Claude on 2026-11-29 from the course's exercise page (the problem statement), which is readable without a login. The lesson page needs a login; Claude read it later the same day in Michael's logged-in Chrome session and compared the draft with it. The approach matched the course's; what was added from the lesson is listed below. New wording, new examples, new list of test cases; nothing of the lesson was saved. Michael asked for it (the question is logged in the Pair Sum - Sorted notes). It is a draft for him to correct and put in his own words; "What went wrong first" is empty because only he knows.
- Added from the lesson on 2026-11-29: the course's check that skips the swap when both pointers are on one index, why the search is for non-zero values, and the course's name for the pattern (unidirectional traversal). The course's own test table has the same cases as the draft apart from negative values and scattered repeats, which are Claude's.
- Seen in the course's editor on 2026-11-29: the method the solution calls is the copy-to-a-second-list version. The two-pointer method, `shiftNonZerosToTheStart`, is commented out at the call, and as written it would change nothing: `left` and `right` both start at 0 and the loop runs `while (left < right)`, so it never starts. The condition wants to be `right < nums.size()`. Whether this is the wrong turn for "What went wrong first" is Michael's to say.
- Michael's solution was brought in on 2026-11-29 as `ShiftZerosToTheEnd.java`, as he wrote it on the course's site, and `ShiftZerosToTheEndTest` replaced the placeholder. What the build changed is in the Pair Sum - Sorted notes. The tests pass through the copy version; the two-pointer method is still the one with the loop that never runs, and it is his to fix.

<!-- Things still not understood, claims not yet verified, ideas for the article. -->
