---
title: "Largest Container"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Largest Container

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Two Pointers". Plan item W004 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-11-20, on the course's site. The date is assigned, not recorded: Michael set the first nine problems at one a weekday up to 27 November 2026.

## The problem, in my own words

You get an array of heights, none negative. Picture each as a vertical line standing at its index. Choose two lines; with the floor between them they make a container. Return the most water any such container can hold: the distance between the two lines times the height of the shorter one.

With `[1, 5, 2, 6, 3]` the answer is `10`: the lines at indexes 1 and 3 are 2 apart and the shorter is 5.

## The signal

The answer depends on a pair of positions, and one part of it (the width) is largest when the pair is at the two ends and only shrinks from there. So start at the ends and ask which pointer could possibly be worth moving.

## Solution

**The approach that fails first.** Work out the water for every pair and keep the largest. O(n²).

**Two pointers, moving inward.** Start with `left` at the first line and `right` at the last, the widest container there is. Record its water, then move:

- the shorter line limits the water. Keeping it and moving the taller one inward gives a narrower container with a limit no higher, so it cannot do better. Move the shorter one;
- if the two are equal, moving only one leaves the other as the same limit on a narrower container, so nothing is lost by moving both.

Stop when the pointers meet, and return the largest value seen.

**What stays true.** The best container not yet measured has both its lines between `left` and `right`. Each move drops a line whose best possible partner has already been measured.

**Cost.** O(n) time, O(1) extra space.

**Cases the tests should cover.**

| Case | Why |
|---|---|
| empty, one line | no container: 0 |
| lines with a zero at each end | width without height holds nothing |
| all the same height | the equal case; the answer is the two ends |
| strictly rising, strictly falling | only one pointer ever moves |
| the best pair is in the middle, not at the ends | width alone does not win |
| two lines | the smallest real container |

**Code.** [`LargestContainer`](LargestContainer.java), with tests in [`LargestContainerTest`](../../../../../test/java/learn/challenges/largestcontainer/LargestContainerTest.java). The class is Michael's code from the course's editor, with the course's method names. `largest_container` calls `innerPointers`. The brute force is kept as a private method that nothing calls.

## What went wrong first

Nothing that the record shows: the Submissions tab has one run, accepted, on 21 November 2026. Anything that went wrong before the first submit is not recorded.

This section was written by Claude on 2026-11-29 from the course's Submissions tab, which keeps the code of every run. The site does not show which case failed, so where a reason is given it is read from the code, not recorded. Michael to correct.

## Topics used

Two pointers (inward). No topic article yet.
