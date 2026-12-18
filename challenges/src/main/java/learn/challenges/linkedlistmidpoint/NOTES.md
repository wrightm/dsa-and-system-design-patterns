# Notes: Linked List Midpoint

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

### 2026-12-18: (solution pasted; "I have also finished" the course exercise)

Fast and slow pointers, `while (fast != null && fast.next != null)`, return `slow`. Correct first time. Traced: empty list gives null, one node gives itself, `1 → 2 → 3 → 4 → 5` gives 3, and `1 → 2 → 3 → 4` gives 3, the second of the two middles. The loop condition decides which middle: stopping on `fast.next != null` lands on the second; stopping on `fast.next.next != null` instead (as in his W018 code) would land on the first. About n/2 moves, so O(n) time and O(1) space. Claude did not open the exercise page, so which middle the course asks for is taken from his having finished it, not checked.

## Loose ends

<!-- Things still not understood, claims not yet verified, ideas for the article. -->

- Which middle the course asks for on an even-length list is taken from Michael having finished the exercise; the page was not opened.
