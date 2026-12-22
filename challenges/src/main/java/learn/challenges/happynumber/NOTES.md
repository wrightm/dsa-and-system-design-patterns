# Notes: Happy Number

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

### 2026-12-21: I do not understand modulo 10 and how that gets the last digit, and the division of 10. I need this explained better with examples and why it works

Asked about the course's `get_next_num` picture for x = 123. What resolved it: any number is "whole tens + leftover", like paying £123 in £10 notes and £1 coins: 12 notes and 3 coins, so 123 = 12 × 10 + 3. `x / 10` counts the whole tens (12) and `x % 10` is the leftover (3). The leftover is always the ones column, which is the last digit. `%` is the school remainder (17 ÷ 5 = 3 r 2). Java `int` division throws the fraction away, so 123 / 10 is 12, not 12.3, and every digit slides one column right while the last one falls off. Table of 123, 47, 80, 9 and 1 to show the edge cases: under 10, `x / 10` is 0 and `x % 10` is x itself, which is why the loop stops when x reaches 0. The digits come out right to left, and that doesn't matter for a sum. Exercises given: 58, 100 and the full loop for 89.

### 2026-12-21: so how does this work then (pasted the course's `getNextNum`)

Follow-up to the modulo question. The method is the same digit loop written in Java: `digit = x % 10` reads the last digit, `x /= 10` chops it off, `next_num += digit * digit` adds the square, and `while (x > 0)` stops once every digit has been chopped. Traced as a table for 123: digits 3, 2, 1, totals 9, 13, 14, then x = 0 stops it. Two points: read the digit before chopping (swap the lines and the last digit is lost), and the stop test is `x > 0`, so a single digit still gets its pass and zero digits are read too (100 → 0, 0, 1 → 1). This is the "next" of the linked-list picture: `slow` calls it once per move, `fast` twice. The code was the course's, so Michael was asked to write his own version in `HappyNumber.java`.

### 2026-12-21: from 123 how is the next number 14?

"Next number" here is the problem's rule applied to 123, not 123 + 1: split it into digits, square each one and add, so 1² + 2² + 3² = 1 + 4 + 9 = 14. Then the same rule is applied to 14 (→ 17 → 50 → 25 …) until it reaches 1 or repeats. The course's loop reads the digits right to left, so its running total went 9, 13, 14, which is the same sum. Worth saying early in the article: "next" means "the rule applied", the way `node.next` does in a list, not "plus one".

### 2026-12-22: first attempt (pasted, no words), correct

`happy_number` with fast and slow pointers and his own `getNextNumber`. Moves both pointers, then checks `fast == 1` (true) before `fast == slow` (false). Correct first time. Traced on 2: `slow` and `fast` meet on 20 after 8 moves, never on 1. The order of the checks matters: a happy sequence ends with both pointers on 1, where `fast == slow` is also true, so checking the meeting first would call every happy number unhappy. `fast` can't skip 1, because 1 leads to 1. Unlike W018, no null checks are needed, since the sequence never ends. Tested on 1, 23, 2, 100, every happy number up to 50, and `Integer.MAX_VALUE`.

### 2026-12-22: can you simply explain the time complexity to me

Total = number of moves × cost per move. One `getNextNumber` call does one pass per digit, and the digit count grows like log₁₀ n (×10 adds one digit: 9, 99, 999 …, and the biggest int has 10), so the first call is O(log n). After that each digit adds at most 9² = 81, so even a 10-digit number goes to at most 810, and from there everything stays below 1,000 with at most 3 digits. With fewer than 1,000 values to visit, the pointers meet or `fast` reaches 1 within a fixed number of moves that doesn't depend on n, so the rest is O(1). Total O(log n). Space O(1): only `slow`, `fast` and a running total, where a `HashSet` would store the sequence.

## Loose ends

<!-- Things still not understood, claims not yet verified, ideas for the article. -->

- Checked with a throwaway Python script on 2026-12-22, not with a repo test: every unhappy number from 1 to 999 falls into the 4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 loop, and no number below 1,000 has a next number above 243. Add a test before the article claims it.
- `happy_number` is an instance method, unlike the static methods in the earlier challenges. Harmless; noted in case he wants them consistent.
