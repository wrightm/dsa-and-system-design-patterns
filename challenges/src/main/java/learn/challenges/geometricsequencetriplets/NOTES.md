# Notes: Geometric Sequence Triplets

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

### 2026-12-01: can we walk through this problem and what we need to find I am not sure and the different solutions

Asked with a link to the course's lesson, after Claude's first route (problem, "stand on the middle", traps, cases) had not made the task itself clear. Claude read the lesson in his browser session, in a tab of its own, closed it and saved nothing.

What Claude explained, with `[5, 1, 5, 25, 5, 25]` and a ratio of 5 (answer 3):

- what is being counted: sets of three positions, left to right, where each value is the one before it times the ratio. Positions, not values, so equal values in different places make different triplets, and a 5 that comes before the 1 cannot follow it;
- three solutions: try every three positions (O(n³)); treat each position as the middle and scan left for `x / r` and right for `x * r` (O(n²)); the same, with the two scans replaced by two maps of counts, one for the left and one for the right, kept up to date as the middle moves (O(n));
- a table of the two maps at every step of the walk.

The example Claude used in its first route, `[2, 1, 2, 4, 8, 8]` with a ratio of 2, turned out to be the course's own, so it stays out of the repo. Whether this explanation resolved it is not recorded yet.

Follow-up, same day, a wrong turn worth keeping. His first brute force had the three loops right (`i < j < k`) but the wrong test inside them. It skipped any triplet where one of the three values did not divide by `r`, then divided all three by `r` and counted the triplet if the three results were strictly increasing. That tests "three multiples of `r` that go up", not "each is the one before times `r`". Two examples Claude gave to show it:

- `[5, 1, 5, 25, 5, 25]`, `r = 5`: the answer is 3 and every valid triplet starts with 1. 1 does not divide by 5, so all three are skipped and the method returns 0.
- `[5, 10, 15]`, `r = 5`: the quotients are 1, 2, 3, which go up, so it counts 1. But 10 × 5 is 50, not 15: the answer is 0.

The idea that got mixed in is the divisibility check, which belongs to the later versions that divide the middle value to find the first. The brute force never needs to divide: it has all three values in hand and can check them by multiplying.

He then rewrote the test as `y == (x*r) && z == (y*r)`, which is the definition and is correct. Left to think about: `x*r` and the count are `int`, so large values or a very long run of equal values with `r = 1` would overflow.

Second wrong turn, same day, in the version that stands on the middle and scans both sides. The shape was right, with the divisibility check now in the right place, but two lines were off:

- the totals were combined with `leftCount + rightCount`. A middle with nothing on its left still scored its right-hand matches, so `[5, 1, 5, 25, 5, 25]` with `r = 5` came to 10, not 3. A triplet needs one partner from each side, and any left partner can go with any right partner, so the counts multiply; with 0 on either side the product is 0, which is what stops half-triplets being counted;
- the left scan ran `while(left > 0)`, so position 0 was never read. `[1, 5, 25]` with `r = 5` shows it: the 1 at position 0 is the only possible first value.

His next paste fixed the left scan (`while(left >= 0)`) and started the outer loop at 1, which is harmless because position 0 has nothing on its left. The `leftCount + rightCount` line was unchanged, so the first explanation of why the counts multiply had not landed. Traced by hand it still gives 10 for `[5, 1, 5, 25, 5, 25]` and 3 for `[1, 5, 25]`, where the answers are 3 and 1. Claude's second try at it was a grid: left partners down the side, right partners across the top, one triplet per cell.

The paste after that kept the sum and put special cases in front of it: skip when either count is 0, add 1 when both are 1, otherwise add `leftCount + rightCount`. That patches exactly the cases the two counter-examples showed (`[1, 5, 25]` now gives 1) and leaves the rest wrong: 1 left and 2 right adds 3 where there are 2 triplets, so `[5, 1, 5, 25, 5, 25]` gives 4, not 3; 2 left and 3 right adds 5 where there are 6. Worth keeping for the article: fixing the cases a test names is not the same as fixing the rule. Claude's third try: list the triplets one left partner at a time, so each left partner adds `rightCount` of them, and show that the two special cases are what the product gives without being asked.

The paste after that had `count += leftCount * rightCount` and no special cases. It is correct on the five inputs traced by hand: 3 for `[5, 1, 5, 25, 5, 25]`, 1 for `[1, 5, 25]`, 0 for `[5, 10, 15]`, 0 for `[25, 5, 1]` (all `r = 5`) and 1 for `[5, 5, 5]` with `r = 1`. So listing the triplets one left partner at a time is what landed, on the third try. Not run yet: the code is not in the repo.

Follow-up, same day, after the picture of one value joining the left tally and one leaving the right. His plan for the map version, in his words: "put these in a right map and counting the frequency / then loop over the loop / minus the value frequency by one we are on / find the left value from the left map which will be added to at the end and then the right value fro the map and times the together. / ok that makes sense on the ordering and its import right map is right value and left map is filled in after the fact on the left". The plan is right and so is the order. Two things it does not mention, which Claude pointed out: the divisibility check before looking up `x / r`, and that a value missing from a map has to count as 0.

### 2026-12-01: so there is the order

Said after Claude confirmed his plan for the map version. Claude read it as "so the order of the three steps matters?" and said so. Answer: yes, and `[5, 5, 5]` with `r = 1` (answer 1) shows both halves, because with `r = 1` the value looked up on each side is `x` itself.

- Count before leaving the right map: the middle 5 sees itself on the right. The totals per position become 0 × 3, 1 × 2, 2 × 1 = 4, not 1.
- Join the left map before counting: the middle 5 sees itself on the left. The totals become 1 × 2, 2 × 1, 3 × 0 = 4, not 1.

With any other ratio the two lookups are for values different from `x`, so the wrong order gives the right answer by luck (unless `x` is 0, where `x / r` and `x * r` are both 0 again). That is why `r = 1` has to be a test case.

Follow-up, same day: he pasted the map version, `optimisedFurther`. It is correct, with the three steps in the right order, `getOrDefault` for the missing values, and the divisibility check wrapped round the count only, so the maps stay up to date for a middle that is skipped. All twelve cases pass for all four methods.

## Loose ends

- The page's problem, signal and solution sections are Claude's draft of 2026-12-01, in new wording with an example of its own. Michael to read it and put it in his own words.
- "What went wrong first" is Claude's account of the session, for Michael to correct.
- Michael's three versions were brought in on 2026-12-01 as he pasted them, and made public so the tests can call them. Spotless reformatted them and nothing else changed. The public method's name, `geometric_sequence_triplets`, is the course's. Its Java signature (`ArrayList<Integer>`, `int`) is Claude's guess from his pasted methods.
- Whether the course's site accepted the solution is not recorded. The "Solved" date is the day the tests here passed.
- A ratio of 0 throws in `optimised` and `optimisedFurther` (`x % r`). Whether the course allows it is not checked.
- Overflow: the count and `x * r` are `int`. Not tested. Michael's to change if he wants `long`.
- `optimised` is the O(n²) version and `optimisedFurther` the O(n) one. The names are his.
- "Whether this explanation resolved it is not recorded yet", above: his brute force followed directly, so the task was clear by then.

<!-- Things still not understood, claims not yet verified, ideas for the article. -->
