# Notes: Linked List Reversal

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

No questions were asked for this problem. On 2026-12-03 Michael pasted two finished versions with no message: a recursive `linked_list_reversal` and a loop, `linked_list_reversal2`. Nothing below is his question; it is a record of what was brought in.

## Loose ends

- The page's problem, signal and solution sections are Claude's draft of 2026-12-03, in new wording with an example of its own (`3 → 8 → 5 → 2`). Michael to read it and put it in his own words.
- "What went wrong first" is empty of content: both versions arrived finished, so no wrong turn is recorded. Michael to fill in.
- The two versions were brought in as pasted. Spotless reformatted them. One change beyond that: `linked_list_reversal2` was `private` and is now `public`, so the tests can call it. It is still an instance method while `linked_list_reversal` is static, as pasted.
- `ListNode` is Claude's, written so the code compiles here: a public `val`, a public `next` and a one-argument constructor. The field names come from his code (`head.next`); `val` and the constructor are guesses at the course's class.
- The tests are Claude's: 8 cases against both versions, plus a million nodes through the loop, and a million nodes through the recursive version expecting `StackOverflowError`. That last test depends on the JVM's default thread stack size; a build run with a much larger stack would fail it.
- Whether the course's site accepted either version is not recorded. The "Solved" date is the day the tests here passed.
- Not tried: a recursive version that carries `prev` as a parameter. Java does not remove tail calls, so it would still use a frame per node; not checked here.

<!-- Things still not understood, claims not yet verified, ideas for the article. -->
