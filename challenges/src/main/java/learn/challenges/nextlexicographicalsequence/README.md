---
title: "Next Lexicographical Sequence"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Next Lexicographical Sequence

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Two Pointers". Plan item W006 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-11-24, on the course's site. The date is assigned, not recorded: Michael set the first nine problems at one a weekday up to 27 November 2026.

## The problem, in my own words

You get a string of lower-case letters, at least one. Rearrange its letters into the next string in dictionary order: the smallest arrangement that is still larger than the one given. If the string is already the largest arrangement, wrap round and return the smallest, which is the letters in ascending order.

`"abdc"` becomes `"acbd"`. `"cba"` is already the largest, so it becomes `"abc"`.

## The signal

The smallest possible increase means changing as little as possible, as far to the right as possible. So the work starts from the right-hand end: find the first place, reading leftwards, where a change can make the string larger, and keep everything to its left as it is.

## Solution

**The approach that fails first.** Generate every arrangement, sort them and take the one after the input. That is n! arrangements.

**Three steps, all from the right.**

1. **Find the pivot.** Walk left from the end while each letter is at least as large as the one after it. That stretch never rises from left to right, so it is already the largest arrangement of its own letters and cannot be raised. The letter just before it is the pivot: the rightmost letter that is smaller than its right-hand neighbour.
2. **No pivot.** If the walk reaches the start, the whole string is non-increasing. Reverse it and return.
3. **Swap, then reverse.** In that stretch, find the rightmost letter that is larger than the pivot; it is the smallest letter there that still beats it. Swap the two. The stretch is still non-increasing, so reverse it to make it non-decreasing, the smallest it can be.

For `"abdc"`: the pivot is `b`; the rightmost larger letter is `c`; after the swap it is `"acdb"`; reversing `"db"` gives `"acbd"`.

**Why "rightmost" in step 3.** With repeated letters, taking the rightmost of the equal candidates keeps the stretch non-increasing after the swap, so a plain reverse is enough.

**"Non-increasing", not "decreasing".** Neighbouring letters can be equal, as in `"abcc"`, whose largest arrangement is `"ccba"`. "Decreasing" would say each letter is strictly smaller than the one before, which is false there, and it is the equal letters that decide whether the comparisons are `>=` or `>`. The course makes the same point about saying it precisely in an interview.

**Cost.** O(n) time: each step is one pass at most. O(n) extra space in Java, because a `String` cannot be changed in place and the work is done on a `char[]`.

**Cases the tests should cover.**

| Case | Why |
|---|---|
| one letter | it is its own next |
| two letters ascending, descending | the smallest step and the smallest wrap |
| all the same letter | no pivot; the result equals the input |
| fully descending | wraps to ascending |
| fully ascending | only the last two swap |
| pivot in the middle | all three steps run |
| repeated letters around the pivot | "at least as large" and "rightmost larger" both matter |

**Code.** [`NextLexicographicalSequence`](NextLexicographicalSequence.java), with tests in [`NextLexicographicalSequenceTest`](../../../../../test/java/learn/challenges/nextlexicographicalsequence/NextLexicographicalSequenceTest.java). The class is Michael's code from the course's editor, with the course's method names. It follows the steps above: find the pivot, swap it with the rightmost larger letter, reverse what follows.

## What went wrong first

Nothing that the record shows: the Submissions tab has one run, accepted, on 23 November 2026. Anything that went wrong before the first submit is not recorded.

This section was written by Claude on 2026-11-29 from the course's Submissions tab, which keeps the code of every run. The site does not show which case failed, so where a reason is given it is read from the code, not recorded. Michael to correct.

## Topics used

Two pointers (the course calls this staged traversal: one pointer finds the pivot, then a second is placed relative to it; the reverse is an inward pair). No topic article yet.
