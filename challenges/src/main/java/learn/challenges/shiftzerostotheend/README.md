---
title: "Shift Zeros to the End"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Shift Zeros to the End

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Two Pointers". Plan item W005 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-11-23, on the course's site. The date is assigned, not recorded: Michael set the first nine problems at one a weekday up to 27 November 2026.

## The problem, in my own words

You get an array of integers. Rearrange it in place so that every zero is at the end and the other values keep the order they had. Nothing is returned; the array itself changes.

`[4, 0, 0, 7, 1, 0]` becomes `[4, 7, 1, 0, 0, 0]`.

## The signal

"In place" rules out building a second array, and "keep the order" rules out swapping zeros with whatever is at the far end. What is left is one pointer that reads and one that marks where the next kept value goes: two pointers moving the same way.

## Solution

**The approach that fails first.** Copy the non-zero values into a new array, pad with zeros and copy back. Right answer, but O(n) extra space when the problem asks for none. Swapping each zero with the last non-zero value is in place but scrambles the order.

**Two pointers, same direction.** `left` is the index where the next non-zero value belongs. `right` walks the array from the start:

- if the value at `right` is not zero, swap it with the value at `left`, then move `left` up one;
- either way, move `right` up one.

**What stays true.** Everything before `left` is non-zero and in its original order. Everything from `left` up to `right` is zero. The swap moves a non-zero value to the front of the run of zeros and sends one zero to the back of it, so both halves of the claim survive.

When `left` and `right` are on the same index the swap does nothing; it happens until the first zero is met. The course skips the swap in that case with a check that the two indexes differ. That saves a pointless write and changes nothing else.

**Why look for non-zero values, not zeros.** The copy-to-a-new-array version already has the idea in it: it only ever places non-zero values, and the zeros are whatever is left over. The in-place version keeps that and drops the second array.

**Cost.** O(n) time, O(1) extra space.

**Cases the tests should cover.**

| Case | Why |
|---|---|
| empty, one zero, one non-zero | nothing to move |
| no zeros | the array must come back unchanged |
| all zeros | `left` never moves |
| zeros already at the end | unchanged |
| zeros at the start | every value has to cross them |
| zeros scattered, with repeated non-zero values | order is kept, checked against the expected array |
| negative values | only zero is special |

**Code.** [`ShiftZerosToTheEnd`](ShiftZerosToTheEnd.java), with tests in [`ShiftZerosToTheEndTest`](../../../../../test/java/learn/challenges/shiftzerostotheend/ShiftZerosToTheEndTest.java). The class is Michael's code from the course's editor, with the course's method names. What runs is the copy version: `shiftZerosToTheEnd` calls `shiftZerosToTheEndNaive`, which uses O(n) extra space. The two-pointer method, `shiftNonZerosToTheStart`, is in the class but the call to it is commented out and its loop never runs, because both pointers start at 0 and the condition is `left < right`. The tests pass through the copy version and will check the two-pointer one as soon as it is the method called.

## What went wrong first

Nothing failed on the site: the Submissions tab has two runs of the same code, both accepted, on 22 November 2026. What went wrong is in the code itself. The accepted version is the copy version, with O(n) extra space. The two-pointer method was written but never ran: both pointers start at 0 and the loop is `while(left < right)`, so it stops before it starts, and the call to it is commented out. The condition wants to be about `right` reaching the end of the array.

This section was written by Claude on 2026-11-29 from the course's Submissions tab, which keeps the code of every run. The site does not show which case failed, so where a reason is given it is read from the code, not recorded. Michael to correct.

## Topics used

Two pointers (same direction: a reader and a writer; the course calls this unidirectional traversal). No topic article yet.
