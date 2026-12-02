---
title: "Geometric Sequence Triplets"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Geometric Sequence Triplets

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Hash Maps And Sets". Plan item W011 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-12-01.

## The problem, in my own words

You get an array of integers and a ratio `r`. Count the ways of picking three positions, left to right, so that each value is the one before it times `r`. The answer is a count, not the triplets themselves.

With `[5, 1, 5, 25, 5, 25]` and `r = 5` the answer is 3:

```
r = 5        a valid triplet looks like:   x  →  x × 5  →  x × 25
                                           1  →    5    →   25

index:   0   1   2   3   4   5
value:   5   1   5   25  5   25

             1 → 5 → 25              positions 1, 2, 3
             1 → 5 ────────→ 25      positions 1, 2, 5
             1 ────────→ 5 → 25      positions 1, 4, 5
```

Two rules do all the work:

- Positions are counted, not values. All three triplets read "1, 5, 25", but they use different positions, so each counts.
- Order matters. The 5 at position 0 is never used: it comes before the 1, so it cannot follow it.

Things the statement leaves to you to ask about: fewer than three values (the answer is 0), a ratio of 1 (three equal values make a triplet), zeros, negative values and a negative ratio, a ratio of 0, and whether the count can outgrow an `int`.

## The signal

The three values of a triplet are tied together by `r`, so knowing one of them fixes the other two. That turns "search for triplets" into "look up two known values", and a lookup asked many times points at a hash structure.

The second signal is the word "count" beside repeated values. It is not enough to know that a value is present; you need to know how many copies there are on each side. That is a hash map from value to frequency, not a hash set.

## Solution

Three versions, each fixing what the one before wastes. All the pictures use `[5, 1, 5, 25, 5, 25]` with `r = 5` unless they say otherwise.

### 1. Try every three positions

Three nested loops over `i < j < k`. With all three values in hand, the test is the definition: the second is the first times `r`, and the third is the second times `r`.

```
i  j  k      values        valid?
0  1  2      5, 1, 5       ✘
0  1  3      5, 1, 25      ✘
...
1  2  3      1, 5, 25      ✔
...          20 picks of three from 6 values
```

Nothing is divided here, only multiplied. O(n³) time, O(1) extra space.

### 2. Stand on the middle and look both ways

If the middle value is `x`, the first has to be `x / r` and the last has to be `x × r`. So stand on each position in turn, count the matches on the left, count the matches on the right, and multiply.

```
standing on the 5 at position 2

         left of me     me     right of me
value:   5    1         5      25   5   25
need:    5 / 5 = 1             5 × 5 = 25
found:        ✔                ✔        ✔
         1 copy                2 copies

triplets with this middle:  1 × 2 = 2
```

**Why the middle.** Standing on the first value, both partners are to the right and you still have to check which of them comes first. Standing on the middle, one partner is on each side, so the order is right without a check.

**Why multiply.** Every left partner can finish with every right partner. List them one left partner at a time, here for `[1, 1, 5, 25, 25, 25]`, standing on the 5:

```
left partner at pos 0 can finish with:   pos 3,  pos 4,  pos 5     → 3 triplets
left partner at pos 1 can finish with:   pos 3,  pos 4,  pos 5     → 3 triplets
                                                                     ─────────
                                                                     6 triplets
```

Each left partner brings a full set of right partners, so it is 2 lots of 3. The same thing as a grid, one triplet per cell:

```
                    right partner
                 25 (pos 3)   25 (pos 4)   25 (pos 5)
left   1 (pos 0)     ■            ■            ■
       1 (pos 1)     ■            ■            ■
```

With no partner on one side the grid has no rows or no columns, and the product is 0. No special case is needed.

**The divisibility check.** `x / r` is integer division, so it has to be exact. With `[1, 7, 35]` and `r = 5`, a middle of 7 would look for `7 / 5 = 1` on its left and `35` on its right, find both, and count a triplet that is not there. So a middle that does not divide by `r` is skipped.

O(n²) time: one loop outside, and two scans inside that between them read every other position. O(1) extra space.

### 3. Two maps of counts in place of the two scans

Look at what the scans read when the middle moves one place to the right:

```
standing on position 2                standing on position 3

 5   1  [5]  25   5   25               5   1   5  [25]  5   25
 └─left─┘    └──right──┘               └──left──┘       └right┘
```

The left side gained one value and the right side lost one. Everything else is the same, and the scans read all of it again. So keep a tally of each side, a map from value to how many copies, and make only those two changes per step. The right map starts with the whole array in it and the left map starts empty. At each position, in this order:

1. take yourself out of the right map;
2. if `x` divides by `r`, add `left[x / r] × right[x × r]` to the total;
3. put yourself into the left map.

```
start:   left { }                  right { 5:3, 1:1, 25:2 }

pos  x    right after step 1      left[x/5] × right[x×5]      left after step 3
0    5    { 5:2, 1:1, 25:2 }      left[1]=0 × right[25]=2 = 0    { 5:1 }
1    1    { 5:2, 1:0, 25:2 }      1 does not divide by 5: skip   { 5:1, 1:1 }
2    5    { 5:1, 1:0, 25:2 }      left[1]=1 × right[25]=2 = 2    { 5:2, 1:1 }
3    25   { 5:1, 1:0, 25:1 }      left[5]=2 × right[125]=0 = 0   { 5:2, 1:1, 25:1 }
4    5    { 5:0, 1:0, 25:1 }      left[1]=1 × right[25]=1 = 1    { 5:3, 1:1, 25:1 }
5    25   { 5:0, 1:0, 25:0 }      left[5]=3 × right[125]=0 = 0   { 5:3, 1:1, 25:2 }

total: 0 + 2 + 0 + 1 + 0 = 3
```

**What stays true.** At every step each value of the array is in exactly one of three places: the left map, the right map, or under your feet.

**The order of the three steps matters.** With `r = 1` the value looked up on each side is `x` itself, so a middle that is still in a map counts itself. `[5, 5, 5]` with `r = 1` has one triplet:

```
right order: leave right, count, join left

pos   right after leaving   left      left[5] × right[5]
0     { 5:2 }               { }       0 × 2 = 0
1     { 5:1 }               { 5:1 }   1 × 1 = 1
2     { 5:0 }               { 5:2 }   2 × 0 = 0
                                      total 1  ✔

wrong order: count before leaving the right map

pos   right (still in it)   left      left[5] × right[5]
0     { 5:3 }               { }       0 × 3 = 0
1     { 5:2 }               { 5:1 }   1 × 2 = 2
2     { 5:1 }               { 5:2 }   2 × 1 = 2
                                      total 4  ✘
```

Joining the left map before counting goes wrong the same way, also giving 4. With most other inputs the lookups are for values different from `x`, and the wrong order gives the right answer by luck. That is why a ratio of 1 has to be among the tests.

**Two details.** A middle that does not divide by `r` skips step 2 only: steps 1 and 3 still happen, or the maps go out of date. And a value a map has never held has to count as 0, as with `right[125]` above.

**Cost.** O(n) expected time: one pass to fill the right map and one pass over the middles, with a constant number of map operations each. O(n) extra space for the two maps.

| Version | Time | Extra space |
|---|---|---|
| 1, every three positions | O(n³) | O(1) |
| 2, middle, scanning both sides | O(n²) | O(1) |
| 3, middle, two maps of counts | O(n) expected | O(n) |

**Cases the tests cover.**

| Case | Why |
|---|---|
| empty array, and two values | fewer than three positions gives 0 |
| `[1, 5, 25]` | the smallest hit; catches a left scan that stops before position 0 |
| `[5, 1, 5, 25, 5, 25]` | equal values in different places are different triplets |
| `[1, 1, 5, 25, 25, 25]` | 2 on the left and 3 on the right is 6, not 5 |
| `[25, 5, 1]` | the right values in the wrong order |
| `[5, 10, 15]` | adding the ratio is not multiplying by it |
| `[1, 7, 35]` | a middle that does not divide by the ratio |
| `[5, 5, 5]` and `[5, 5, 5, 5]` with `r = 1` | the middle must not count itself (1 and 4) |
| `[0, 0, 0]` | zeros form a triplet with any ratio |
| `[1, -2, 4]` with `r = -2` | a negative ratio |

**Not handled.** A ratio of 0 makes `x % r` throw in versions 2 and 3. The count and `x * r` are `int`, so very large values, or a long run of equal values with `r = 1`, would overflow. No test covers either.

**Code.** [`GeometricSequenceTriplets`](GeometricSequenceTriplets.java), with tests in [`GeometricSequenceTripletsTest`](../../../../../test/java/learn/challenges/geometricsequencetriplets/GeometricSequenceTripletsTest.java). The class is Michael's code. `bruteForce` is version 1, `optimised` is version 2 and `optimisedFurther` is version 3, which `geometric_sequence_triplets` calls. The tests run every case against all four methods.

## What went wrong first

Three things, in the order they happened on 1 December 2026.

**The brute force tested the wrong property.** The three loops were right from the start. The test inside them skipped any triplet in which one of the values did not divide by `r`, then divided all three by `r` and counted the triplet if the results went up. That is "three multiples of `r` in increasing order", not a geometric sequence. It returned 0 for the example above, because every valid triplet starts with 1, and it counted `[5, 10, 15]`, which adds 5 each time. The divisibility check is a real part of this problem, but it belongs to the versions that divide the middle value. The brute force holds all three values and only ever multiplies.

**The left scan stopped one short.** `while (left > 0)` never reads position 0. `[1, 5, 25]` shows it, because the only possible first value is at position 0.

**The two counts were added, not multiplied.** This took three tries to clear. The first version of the line was `leftCount + rightCount`, which scores a middle that has partners on one side only: the example came to 10, not 3. The next version kept the sum and put special cases in front of it (skip when either count is 0, add 1 when both are 1), which fixed exactly the inputs that had been shown to fail and left the rest wrong: 1 on the left and 2 on the right still added 3 where there are 2 triplets. Neither the argument "any left partner can go with any right partner" nor the grid was what cleared it. Listing the triplets one left partner at a time did: each left partner brings `rightCount` triplets, so the total is `rightCount` added once per left partner. The special cases then turned out to be what the product gives without being asked.

The lesson from the third one: when a rule needs a special case for each example that broke it, the rule is wrong, and the special cases hide that.

This section was written by Claude on 2026-12-01 from the session in which Michael solved the problem. Michael to correct.

## Topics used

Hash maps, as a count of each value: [Hash map](../../../../../../../data-structures/src/main/java/learn/ds/hashmap/README.md).
