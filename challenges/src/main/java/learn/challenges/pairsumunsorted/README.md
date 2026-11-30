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

<!-- The wrong turn, the missed edge case, or "nothing" if it went straight through. -->

## Topics used

Hash maps: [Hash map](../../../../../../../data-structures/src/main/java/learn/ds/hashmap/README.md).
