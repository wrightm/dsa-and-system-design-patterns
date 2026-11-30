---
title: "Triplet Sum"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Triplet Sum

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Two Pointers". Plan item W002 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-11-18, on the course's site. The date is assigned, not recorded: Michael set the first nine problems at one a weekday up to 27 November 2026.

## The problem, in my own words

You get an array of integers in any order. Return every set of three values, taken from three different positions, that adds up to zero. The same three values in a different order count as the same triplet, so each appears once. The order of the triplets, and of the values inside one, does not matter. If there are none, return an empty list.

With `[-2, 0, 1, 1, 2, -1]` the answer is `[-2, 0, 2]`, `[-2, 1, 1]` and `[-1, 0, 1]`.

## The signal

Fix one value `a` and what is left is "find two values that add up to `-a`", which is [Pair Sum - Sorted](../pairsumsorted/README.md) once the array is sorted. "No duplicate triplets" is the second hint: sorting puts equal values side by side, where they can be stepped over.

## Solution

**The approach that fails first.** Three nested loops over every choice of three positions, sorting each hit and keeping the hits in a set to drop repeats. Correct, but O(n³).

**Sort, fix one, close in on the other two.** Sort the array. For each index `i`, treat `nums[i]` as `a` and run two pointers over the part to its right, looking for a sum of `-a`:

- too small: move `left` up;
- too large: move `right` down;
- equal: record the triplet and keep going, because one `a` can have several pairs.

**Duplicates.** Two places, both made easy by the sort:

- if `nums[i]` equals the value before it, skip it: every triplet it could start has already been found;
- after recording a hit, move `left` past every copy of the value it was on. `right` needs no check of its own: once `a` and `b` are chosen, `c` is fixed.

**Early exit.** When `nums[i]` is positive, stop. Everything to its right is at least as large, so no three of them reach zero.

**What stays true.** When the loop reaches `i`, every triplet whose smallest value sits before `i` has been recorded exactly once.

**Cost.** O(n²) time: the sort is O(n log n), and each of up to n values of `a` gets one O(n) pass. Extra space is what the sort uses, leaving out the output. The output itself can hold in the order of n² triplets, which is worth saying if asked.

**Cases the tests should cover.**

| Case | Why |
|---|---|
| empty, one value, two values | too few to make a triplet |
| three zeros | one triplet made of equal values |
| three values that do not reach zero | a triplet exists, but not a valid one |
| many copies of the same three values | one triplet out, not several |
| one `a` with two different pairs | the search must not stop at the first hit |
| all positive, all negative | nothing found; the first also takes the early exit |

**Code.** [`TripletSum`](TripletSum.java), with tests in [`TripletSumTest`](../../../../../test/java/learn/challenges/tripletsum/TripletSumTest.java). The class is Michael's code from the course's editor, with the course's method names. It differs from the description above in one place: it does not move `left` past copies after a hit. It collects the pairs for each `a` and drops a repeat by asking the result list whether it already holds that triplet. That is correct, but each check walks the list, so it costs more than stepping over the copies. It also sorts the list it is given, which a test records.

## What went wrong first

One failed run on 19 November 2026, then accepted.

The failed version found every pair for each `a` and added them all to the result. With repeated values that returns the same triplet more than once. Take `[0, 0, 0, 0]`: with the first 0 as `a`, the pointers find the pair `(0, 0)`, `left` moves up one, and they find `(0, 0)` again. The skip for equal values of `a` was already there; nothing handled equal values of `b`.

The fix that was accepted asks the result list whether it already holds the triplet before adding it. The page above describes the cheaper fix, moving `left` past every copy of the value it was on.

This section was written by Claude on 2026-11-29 from the course's Submissions tab, which keeps the code of every run. The site does not show which case failed, so where a reason is given it is read from the code, not recorded. Michael to correct.

## Topics used

Two pointers (inward), after a sort. No topic article yet.
