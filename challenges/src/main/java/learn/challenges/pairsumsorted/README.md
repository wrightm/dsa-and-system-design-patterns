---
title: "Pair Sum - Sorted"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Pair Sum - Sorted

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Two Pointers". Plan item W001 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-11-17, on the course's site. The date is assigned, not recorded: Michael set the first nine problems at one a weekday up to 27 November 2026.

## The problem, in my own words

You get an array of integers that is already sorted from smallest to largest, and a target. Find two different positions whose values add up to the target and return the two indexes. Any valid pair will do, in either order. If there is no such pair, return an empty array.

With `[-4, 1, 3, 8, 10]` and a target of `11`, the answer is `[1, 4]`, because `1 + 10 = 11`. `[2, 3]` is just as good, because `3 + 8 = 11`.

Things the statement leaves to you to ask about: the array can be empty or hold one value, values can repeat, and values can be negative.

## The signal

The array is sorted, and the question is about a pair. Sorted input means that moving one step right never makes a value smaller and moving one step left never makes it larger, so each comparison can rule out a whole value, not just one pair. A pair plus an order points at two pointers closing in from the ends.

The word "sorted" is easy to read past. It is the one fact that takes this from checking every pair to a single pass.

## Solution

**The approach that fails first.** Try every pair with two nested loops. It is correct, but it takes O(n²) time and never uses the order.

**Two pointers, moving inward.** Put `left` on the first index and `right` on the last, and look at the sum of the two values:

- less than the target: the value at `left` is too small to pair with anything still in play, because `right` already holds the largest value left. Move `left` up one.
- more than the target: by the same argument the value at `right` is too large for anything left. Move `right` down one.
- equal: return the two indexes.

Stop when the pointers meet. A value cannot be paired with itself, so the loop runs while `left < right`.

**What stays true.** If a valid pair exists, both of its indexes are still between `left` and `right`. Each move throws away one index that has just been shown to belong to no valid pair, so the claim survives every step. When the pointers meet with nothing found, there was nothing to find.

**Cost.** O(n) time: each step moves one pointer, and they can move n − 1 times between them. O(1) extra space.

**Cases the tests should cover.**

| Case | Why |
|---|---|
| empty array | nothing to pair |
| one value | a value cannot pair with itself |
| two values that match the target | the smallest hit |
| two values that do not | the smallest miss |
| a repeated value where either copy works | more than one right answer, so the test checks the sum, not fixed indexes |
| one negative and one positive | the sign must not matter |
| all negative | still sorted, still works |
| the pair is the two middle values | both pointers have to move |

**Code.** [`PairSumSorted`](PairSumSorted.java), with tests in [`PairSumSortedTest`](../../../../../test/java/learn/challenges/pairsumsorted/PairSumSortedTest.java). The class is Michael's code from the course's editor, with the course's method names. `pair_sum_sorted` calls `inwardTwoPointer`. The brute force is kept beside it as `bruteForce`, and the tests run every case against all three methods.

## What went wrong first

<!-- The wrong turn, the missed edge case, or "nothing" if it went straight through. -->

## Topics used

Two pointers (inward). No topic article yet.
