---
title: "Longest Chain of Consecutive Numbers"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Longest Chain of Consecutive Numbers

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Hash Maps And Sets". Plan item W010 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-11-30.

## The problem, in my own words

You get an array of integers in no particular order. Return the length of the longest run of consecutive values, like 4, 5, 6, 7, that can be made from its numbers. The numbers of a run do not have to sit next to each other in the array.

With `[9, 1, 4, 7, 3, 2, 8]` the answer is 4. Put the values on a number line and the two runs are easy to see:

```
value:   1  2  3  4  5  6  7  8  9
present: ■  ■  ■  ■  ·  ·  ■  ■  ■
         └─ chain A ─┘        └ chain B ┘
            length 4            length 3
```

Things the statement leaves to you to ask about: an empty array (the answer is 0), repeated values (a value counts once, so `[5, 5, 5]` gives 1), and negative values (`[-1, 0, 1]` is a chain of 3).

## The signal

Every way of solving it keeps asking one question: "is the value `x + 1` somewhere in the array?" A question about membership, asked many times, points at a hash set, which answers it in O(1).

The second signal is easier to miss. The array's order means nothing here: only which values are present matters. That is the number line above, and a set is the number line in code.

## Solution

Four versions, each fixing what the one before wastes. All the pictures use `[9, 1, 4, 7, 3, 2, 8]`.

### 1. Scan the array for every lookup

The version that fails first. From each number, ask "is the next value here?" and answer by reading the array from the left until it turns up.

```
standing on 1, looking for 2:

  [ 9  1  4  7  3  2  8 ]
    ✘  ✘  ✘  ✘  ✘  ✔          6 cells read to find one value

then looking for 3:

  [ 9  1  4  7  3  2  8 ]
    ✘  ✘  ✘  ✘  ✔             5 more

then 4, then 5 (not there: all 7 cells read) ...
```

There are three pieces of work nested inside each other: every starting number, every step along its chain, and a scan for every step. That is O(n³) time in the worst case, with O(1) extra space.

### 2. Sort first

Sorting puts each chain's members side by side, so one pass over the neighbours is enough. Look at the gap between each value and the next:

```
sorted:   1    2    3    4    7    8    9
gap:        +1   +1   +1   +3   +1   +1
count:    1    2    3    4    1    2    3
                         ▲    ▲
                 longest so far: 4    gap is not 1, so the count starts again
```

A repeated value shows up as a gap of 0. It neither extends the chain nor breaks it:

```
sorted:   1    2    2    3
gap:        +1    0   +1
count:    1    2    2    3
```

O(n log n) time for the sort. It also reorders the caller's array, or needs a copy.

### 3. A hash set, walking from every number

Put the values in a hash set, so "is `x + 1` here?" is one lookup with no scan. From every number, walk right while the next value is in the set:

```
start at 1:  1 → 2 → 3 → 4     3 steps, length 4
start at 2:      2 → 3 → 4     2 steps, length 3
start at 3:          3 → 4     1 step,  length 2
start at 4:              4     0 steps, length 1
start at 7:  7 → 8 → 9         2 steps, length 3
start at 8:      8 → 9         1 step,  length 2
start at 9:          9         0 steps, length 1
```

The answer is right, but the picture is a staircase, and the staircase is the cost. Each row is the tail of the row above it: the walk from 2 can never beat the walk from 1, which passes through 2 and goes at least as far. A chain of length k is walked k times, for about k²/2 steps. If the whole array is one chain, that is O(n²).

### 4. Walk only from the left edge of each chain

Stand on each number and look one place to the left:

```
value:        1  2  3  4  5  6  7  8  9
present:      ■  ■  ■  ■  ·  ·  ■  ■  ■
left empty?   ✔  ✘  ✘  ✘        ✔  ✘  ✘
```

1 has nothing at 0 and 7 has nothing at 6, so each is the left edge of its chain. Every other number has a neighbour on its left, which means it sits inside a chain that an earlier number starts.

So before walking right from `x`, ask the set whether `x - 1` is present. If it is, skip `x`. If it is not, `x` starts a chain, and that is the only place a walk is worth making. The staircase collapses to its two top rows:

```
start at 1:  1 → 2 → 3 → 4     length 4
start at 7:  7 → 8 → 9         length 3
```

**What stays true.** Every number is stepped onto by exactly one walk: the one that begins at the left edge of its own chain.

**Cost.** O(n) time, although there is a loop inside a loop. Count touches per number, not loops: one look to the left, and one step onto it during a walk. On the values 1 to 1,000 in any order:

| Version | Lookups in the set |
|---|---|
| 3, walking from every number | about 500,000 |
| 4, walking from left edges only | about 2,000 |

O(n) extra space for the set.

**Repeated values.** The set holds each value once, but the array may not. With `[1, 1, 1, 1, 2, 3]` a loop over the array meets 1 four times, finds nothing at 0 each time, and makes the same walk four times:

```
looping over the array:           looping over the set:

  1  →  1 → 2 → 3                   1  →  1 → 2 → 3
  1  →  1 → 2 → 3                   2  →  skip (1 is present)
  1  →  1 → 2 → 3                   3  →  skip (2 is present)
  1  →  1 → 2 → 3
  2  →  skip
  3  →  skip
```

With many copies of one chain's first value, the left-hand loop is back to O(n²). Loop over the set's values and each edge is met once.

### What is left to gain

Nothing in big-O terms. Every number has to be read at least once, so O(n) is the floor, and version 4 is on it. What remains is smaller. None of it is in the class yet, so no test here backs it.

**Stop early.** Once the best chain is longer than half the distinct values, the search is over: the numbers outside that chain are too few to build a longer one.

```
9 distinct values, best chain so far: 5

value:    1  2  3  4  5  6  7  8  9  10  11
present:  ■  ■  ■  ■  ■  ·  ·  ■  ■  ■   ■
          └──── 5 ─────┘        └─ only 4 left ─┘

5 is more than 4, so stop.
```

When one chain holds most of the values, this skips the look-left checks for the rest of the set. It saves nothing when the chains are all short.

**Start the best at 0 and drop the guard.** The loop already gives the right answer for the two small cases, so the `size < 2` check in front of it is not needed:

```
[]       no values, the loop never runs        best stays 0
[42]     41 is absent, walk finds no 43        best becomes 1
```

Shorter, not faster.

**Know what the set costs.** O(n) is the expected time: it rests on each lookup taking O(1) on average, which is what a hash set promises. The set also pays for that in memory. A hash set of `Integer` keeps each value in an object of its own, reached by following references, where a sorted `int[]` is one block read in a straight line:

```
HashSet<Integer>                      int[] after sorting

table:  [ • ][   ][ • ][ • ][   ]     [ 1 | 2 | 3 | 4 | 7 | 8 | 9 ]
          │         │    │              ──────────────────────────▶
          ▼         ▼    ▼              one block, read left to right
        node      node  node
          │         │    │
          ▼         ▼    ▼
       Integer  Integer Integer
          8        1       4     ...
```

So version 2, the sort, is not out of the running just because O(n log n) is the larger bound. Which one is faster, and at what size, is a question for a benchmark. None has been run here.

**A different problem: the numbers arrive one at a time.** If the answer is wanted after every new number, rebuilding the set and searching again costs O(n) each time. Keep a map from the two ends of every chain to that chain's length instead. A new number can only do three things: stand alone, extend one chain, or join two.

```
before:    1  2  3  ·  5  6
           ■  ■  ■     ■  ■
ends:      1 ↔ 3 (length 3)     5 ↔ 6 (length 2)

add 4:     1  2  3  4  5  6
           ■  ■  ■  ■  ■  ■
ends:      1 ↔ 6 (length 6)
```

Only the two outer ends, 1 and 6, are rewritten: 3 + 1 + 2 = 6. Each new number costs O(1) expected, however long the chains have grown.

**Cases the tests should cover.**

| Case | Why |
|---|---|
| empty array | the answer is 0, not 1 |
| one value | the smallest chain |
| every value the same | a value counts once |
| a repeated value inside a chain, like `[1, 2, 2, 3]` | the repeat must not break or lengthen the chain |
| negatives across zero, like `[-1, 0, 1]` | the sign must not matter |
| two chains of different lengths | the longer one wins, wherever it sits |
| already sorted, and reverse sorted | order must not matter |
| many copies of a chain's first value | catches the loop over the array |

**Code.** [`LongestChainOfConsecutiveNumbers`](LongestChainOfConsecutiveNumbers.java), with tests in [`LongestChainOfConsecutiveNumbersTest`](../../../../../test/java/learn/challenges/longestchainofconsecutivenumbers/LongestChainOfConsecutiveNumbersTest.java). The class is Michael's code. `sorting` is version 2, `bruteForce` is version 3 and `chainStartsOnly` is version 4, which `longest_chain_of_consecutive_numbers` calls. Version 1 was not written. `chainStartsOnly` loops over the array, not the set, so the repeated-values picture above still applies to it. The tests run every case against all four methods.

## What went wrong first

The hash set version looked finished before it was. With the lookup already O(1), the version that walks from every number was written and named `bruteForce`, and the step after it was not obvious: the question "which lookup tells you a number starts its chain?" did not land in words. What cleared it was the number line and the staircase above. Once every walk is drawn, it is plain that most of them are the tail of another, and that the ones worth keeping are those with nothing on their left.

This section was written by Claude on 2026-11-30 from the session in which Michael solved the problem. Michael to correct.

## Topics used

Hash sets: [Hash map](../../../../../../../data-structures/src/main/java/learn/ds/hashmap/README.md).
