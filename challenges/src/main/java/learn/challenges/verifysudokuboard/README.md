---
title: "Verify Sudoku Board"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Verify Sudoku Board

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Hash Maps And Sets". Plan item W008 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-11-26, on the course's site. The date is assigned, not recorded: Michael set the first nine problems at one a weekday up to 27 November 2026.

## The problem, in my own words

You get a 9 by 9 grid of integers from 0 to 9, where 0 means an empty cell. Say whether the board breaks a rule as it stands: no digit from 1 to 9 may appear twice in a row, twice in a column, or twice in any of the nine 3 by 3 boxes. Whether the board can be finished does not matter.

A board with a `5` at row 0, column 0 and another `5` at row 1, column 1 is invalid: different row, different column, same top-left box.

## The signal

Every rule is "no repeats within a group", and "have I seen this before?" is what a set answers in constant time. The only thinking is how to name the group a cell belongs to, and the box is the one that takes a formula.

## Solution

**The approaches that fail first.** To find a repeat in one row, take each digit and search the rest of the row for it: n² comparisons for a row of n. A set of the digits seen so far turns each search into one lookup. Then, with sets, check each row, then each column, then each box, as three separate sweeps. Correct, but three passes and three near-copies of the same loop.

**One pass, three families of sets.** Keep nine sets for rows, nine for columns and nine for boxes. For each cell `(r, c)` holding a digit `d` other than 0:

- if `d` is already in the set for row `r`, column `c` or the cell's box, return `false`;
- otherwise add it to all three.

Return `true` at the end.

**Which box.** Integer division does it: the box is at `(r / 3, c / 3)`, so rows 0 to 2 share a box row, 3 to 5 the next, and so on. The course keeps the box sets in a 3 by 3 array indexed that way. As a single number for a flat array of nine, it is `(r / 3) * 3 + c / 3`.

**Skip the zeros.** Empty cells repeat freely. Forgetting that makes almost every board invalid.

**Cost.** One visit per cell. For a 9 by 9 board both time and space are constant; for an n by n board they are O(n²).

**Cases the tests should cover.**

| Case | Why |
|---|---|
| an empty board, all zeros | valid; zeros are not repeats |
| a correctly completed board | valid, with every set full |
| a repeat in one row only | the row rule |
| a repeat in one column only | the column rule |
| a repeat in one box, different row and column | the box rule and the box formula |
| the same digit in neighbouring boxes, different row and column | valid: box edges are in the right place |
| a valid partial board | the usual case |

**Code.** [`VerifySudokuBoard`](VerifySudokuBoard.java), with tests in [`VerifySudokuBoardTest`](../../../../../test/java/learn/challenges/verifysudokuboard/VerifySudokuBoardTest.java). The class is Michael's code from the course's editor, with the course's method names. One pass with a set per row, a set per column and a 3×3 array of sets for the boxes.

## What went wrong first

Two failed runs on 27 November 2026, then accepted. Neither failed version skipped empty cells. An empty cell is a 0, so the second 0 in any row was reported as a repeat and almost every board came back invalid.

The first failed version also built the column sets as it went (`if the list is shorter than j + 1, add one`). The second run replaced that with nine row sets and nine column sets made up front, which is tidier but was not the bug, and it failed again. The third run added `if (matrixValue == 0) continue;` and passed.

The first fix went to the part of the code that looked untidy, not to the part that was wrong.

This section was written by Claude on 2026-11-29 from the course's Submissions tab, which keeps the code of every run. The site does not show which case failed, so where a reason is given it is read from the code, not recorded. Michael to correct.

## Topics used

Hash sets, which are hash maps with no values: [Hash map](../../../../../../../data-structures/src/main/java/learn/ds/hashmap/README.md).
