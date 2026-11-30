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

**Solved:** 2026-11-18, on the course's site. The date is the accepted run in the course's Submissions tab. An earlier accepted run there is dated 22 August 2026.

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

The loop condition, and it took seven failed runs on 18 November 2026 to find.

The two-pointer loop was first written as `while(i != j)`. On most input that behaves like `i < j`, because the pointers move one step at a time and must meet. On an empty array it does not: `j` starts at `-1`, `i` at `0`, the two are not equal, and the first `nums.get(0)` throws.

The next five runs changed only that one line: `i <= j`, then `i != j && j < 1`, `i != j || j < 1`, `i != j || j > 0`, and back to `i != j`. None of them is the invariant. `i <= j` gets past the empty array but lets a value pair with itself. The seventh run kept `i != j` and added a guard for the empty array in front, with a typo (`num` for `nums`) that did not compile. Fixing the typo was the first accepted run that day.

The last accepted run dropped the guard and wrote `while(i < j)`, which is the condition the page above gives: it is false for an empty array, false for one value, and never lets the pointers cross.

The lesson is to write the condition from what must stay true ("two different positions, `i` to the left of `j`") and not from where the pointers are expected to end up.

This section was written by Claude on 2026-11-29 from the course's Submissions tab, which keeps the code of every run. The site does not show which case failed, so where a reason is given it is read from the code, not recorded. Michael to correct.

## Topics used

Two pointers (inward). No topic article yet.
