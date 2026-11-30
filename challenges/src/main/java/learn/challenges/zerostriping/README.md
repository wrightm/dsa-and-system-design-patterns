---
title: "Zero Striping"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Zero Striping

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Hash Maps And Sets". Plan item W009 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-11-27, on the course's site. The date is assigned, not recorded: Michael set the first nine problems at one a weekday up to 27 November 2026.

## The problem, in my own words

You get a grid of integers with `m` rows and `n` columns. For every cell that holds a zero, set its whole row and its whole column to zero. Change the grid in place.

```
1 2 3        1 0 3
4 0 6   ->   0 0 0
7 8 9        7 0 9
```

## The signal

A cell becomes zero if its row or its column had a zero to begin with, so the question for each cell is two membership tests: "is my row marked?" and "is my column marked?". That is two sets. The harder follow-up, doing it with no extra space, comes from noticing the grid already has a spare row and column to hold the marks.

## Solution

**The approaches that fail first.** Record where every zero is, then for each one walk its row and its column writing zeros. Correct, but a grid full of zeros has m × n of them and each costs m + n writes: O(m × n × (m + n)).

The shortcut that is wrong: zero each row and column the moment a zero is found. The zeros just written are then read as if they were there from the start, and they spread until most of the grid is zero. Marks have to be collected before anything is written.

**Two sets.** First pass: for each zero, add its row to one set and its column to another. Second pass: set a cell to zero if its row or its column is in a set. O(m × n) time, O(m + n) extra space.

**In place, with the first row and column as the marks.**

1. Note in two booleans whether the first row holds a zero and whether the first column does. They are about to be overwritten with marks, so this has to come first.
2. For every other cell that is zero, set the first cell of its row and the first cell of its column to zero.
3. For every other cell, set it to zero if the first cell of its row or of its column is zero.
4. Last, zero the first row if its boolean is set, and the same for the first column.

**Why it is safe to write marks there.** A row or column that holds a zero ends up all zero, so nothing in it needs keeping, its first cell included.

**Why that order.** The marks live in the first row and column, so those two are the last to be written. Zeroing them earlier would turn every mark on. The two booleans exist because, once marks are written, a zero in the first row could be one that was there from the start or a mark, and nothing in the grid says which.

**Cost.** O(m × n) time for both versions. O(1) extra space for the in-place one.

**Cases the tests should cover.**

| Case | Why |
|---|---|
| no zeros | unchanged |
| one cell, zero and non-zero | the smallest grid |
| a single row, a single column | the first row or column is the whole grid |
| one zero in the middle | a cross |
| a zero in the first row only | the first row clears, the first column does not |
| a zero in the first column only | the mirror of that |
| a zero at the top-left corner | both booleans set |
| two zeros sharing a row | no double counting |
| all zeros | unchanged |
| a grid that is not square | rows and columns are not mixed up |

**Code.** [`ZeroStriping`](ZeroStriping.java), with tests in [`ZeroStripingTest`](../../../../../test/java/learn/challenges/zerostriping/ZeroStripingTest.java). The class is Michael's code from the course's editor, with the course's method names. This is the extra-space version, with a list of booleans for the rows and one for the columns in place of hash sets: O(m + n) extra space. The in-place version described above is not written yet.

## What went wrong first

One failed run on 28 November 2026, then accepted. The loop that sets up the column flags was guarded with `matrix.size() > 1` where it needed `> 0`. A matrix with exactly one row got no column flags at all, and the passes that follow then set or read a flag that was not there. Changing the 1 to a 0 was the whole fix.

This section was written by Claude on 2026-11-29 from the course's Submissions tab, which keeps the code of every run. The site does not show which case failed, so where a reason is given it is read from the code, not recorded. Michael to correct.

## Topics used

Hash sets for the first version as described; none for the in-place one. The code in the repo uses lists of booleans, not hash sets, so the hash map article is not linked.
