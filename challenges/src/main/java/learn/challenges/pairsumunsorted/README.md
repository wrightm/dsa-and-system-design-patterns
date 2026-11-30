---
title: "Pair Sum - Unsorted"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Pair Sum - Unsorted

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Hash Maps And Sets". Plan item W007 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-11-25, on the course's site. The date is assigned, not recorded: Michael set the first nine problems at one a weekday up to 27 November 2026.

## The problem, in my own words

You get an array of integers in no particular order, and a target. Return the indexes of two different positions whose values add up to the target, in either order. If there is no such pair, return an empty array.

With `[5, -2, 9, 4]` and a target of `7`, the answer is `[1, 2]`, because `-2 + 9 = 7`.

## The signal

It is [Pair Sum - Sorted](../pairsumsorted/README.md) without the order, and the answer is indexes, so sorting would lose what has to be returned. For each value the question becomes "have I already seen `target - value`, and where?", which is a lookup by value: a hash map from value to index.

## Solution

**The approaches that fail first.** Checking every pair is O(n²). Sorting and using two pointers finds the values in O(n log n) but the indexes are now those of the sorted array, so it needs extra work to map back.

**Two passes with a map.** Call `target - x` the complement of `x`: knowing one value of the pair fixes the other. First pass: put every value and its index in a map. Second pass: for each index `i`, look up the complement and return both indexes if it is there at an index other than `i`. That check is needed because the map already holds `i` itself. With `[3, 3]` and a target of `6` the map holds only the later `3`, at index 1, and index 0 still finds it.

**One pass with a map.** Filling the map and searching it can be the same loop. Keep a map from value to the index where it was seen. For each index `i` with value `x`:

- if the map holds `target - x`, return that index and `i`;
- otherwise put `x → i` in the map.

Return an empty array if the loop ends.

**Why look before putting.** The map only ever holds earlier indexes, so a value can never be paired with itself and the "other than `i`" check from the two-pass version disappears. `[3, 3]` with a target of `6` still works: the second `3` finds the first.

**What stays true.** At index `i` the map holds every value before `i`. If a valid pair exists, it is found when the loop reaches its later index.

**Cost.** O(n) time on average, O(n) extra space for the map. That is the trade against the sorted version, which needed no extra space.

**Cases the tests should cover.**

| Case | Why |
|---|---|
| empty, one value | nothing to pair |
| two values that match, and that do not | the smallest hit and miss |
| the target is twice a value that appears once | must not pair an index with itself |
| the target is twice a value that appears twice | two equal values at different indexes are a pair |
| negative values, a target of zero | signs must not matter |
| the pair is the first and last index | the lookup reaches back the whole way |
| several valid pairs | the test checks the sum and that the indexes differ, not fixed indexes |

**Code.** [`PairSumUnsorted`](PairSumUnsorted.java), with tests in [`PairSumUnsortedTest`](../../../../../test/java/learn/challenges/pairsumunsorted/PairSumUnsortedTest.java). The class is Michael's code from the course's editor, with the course's method names. `pair_sum_unsorted` calls `hashMapReturn`, the one-pass map version. The brute force and a sort-the-indexes version (`sortFirst`) are kept as private methods that nothing calls.

## What went wrong first

Seven failed runs out of ten on 24 November 2026, in two groups.

**Sorting first.** The first version sorted the array and ran two pointers, keeping a map from value to original index so the answer could be given in the original positions. A map holds one index per value, so two equal values share an index: `[3, 3]` with a target of 6 comes back as the same index twice. The second run only changed the order of the two indexes and failed the same way. The third sorted a list of indexes by the values they point at, which keeps every position, and was accepted.

**The hash map.** Four more failures before the one-pass version worked:

- two passes, the first storing each value's index and the second looking up the complement. Nothing stopped a value from finding itself: `[3, 5]` with a target of 6 pairs index 0 with index 0;
- two attempts to patch that with an extra test in the `if`. The second was `y != x`, which stops a value pairing with itself but also throws away the real answer for `[3, 3]`;
- one pass, checking before storing, which is the right shape, but storing the complement as the key (`put(y, i)`) and then looking the complement up. The key has to be the value just seen: `put(x, i)`. That one-word change was the accepted run.

Checking the map before adding the current value is what makes the self-pairing problem go away without a special case: the current index is not in the map yet.

This section was written by Claude on 2026-11-29 from the course's Submissions tab, which keeps the code of every run. The site does not show which case failed, so where a reason is given it is read from the code, not recorded. Michael to correct.

## Topics used

Hash maps: [Hash map](../../../../../../../data-structures/src/main/java/learn/ds/hashmap/README.md).
