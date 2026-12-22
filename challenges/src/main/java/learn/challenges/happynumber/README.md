---
title: "Happy Number"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Happy Number

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Fast and Slow Pointers" ([Happy Number](https://bytebytego.com/courses/coding-patterns/fast-and-slow-pointers/happy-number)). Plan item W020 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-12-22.

## The problem, in my own words

Take a positive whole number and replace it with the sum of the squares of its digits. Keep doing that. If you ever reach 1 the number is happy; if you never do, it is not.

```
23  →  2² + 3²  =  4 + 9   =  13
13  →  1² + 3²  =  1 + 9   =  10
10  →  1² + 0²  =  1 + 0   =   1     reached 1: 23 is happy

 2  →  4  →  16  →  37  →  58  →  89  →  145  →  42  →  20  →  4
       ↑                                                       |
       └───────────────────────────────────────────────────────┘
                                     back at 4: it goes round for ever, 2 is not happy
```

Every number leads to exactly one next number, so the sequence behaves like a linked list where `next` is "sum of squared digits". Either it reaches 1 (and 1 → 1 for ever), or it comes back to a number it has already seen.

<!-- Problem statement and example drafted by Claude on 2026-12-21. -->

## The signal

Each number leads to exactly one next number, so the sequence is a linked list whose `next` is worked out rather than stored. Numbers shrink fast (a 4-digit number gives at most 4 × 81 = 324), so the sequence always ends in a loop. The only question is whether that loop is 1 → 1. Finding a loop in a list is Floyd's fast and slow pointers, as in [Linked List Loop](../linkedlistloop/README.md).

## Solution

[`HappyNumber`](HappyNumber.java), with tests in [`HappyNumberTest`](../../../../../test/java/learn/challenges/happynumber/HappyNumberTest.java).

**The next number (`getNextNumber`).** `n % 10` is the last digit (the leftover once the whole tens are taken out) and `n / 10` drops it, because `int` division throws away the fraction. Read the digit, chop it, add its square, and stop when `n` reaches 0:

```
n = 123   digit 3   square 9   n → 12    total  9
n = 12    digit 2   square 4   n → 1     total 13
n = 1     digit 1   square 1   n → 0     total 14   stop
```

**Fast and slow (`happy_number`).** Both start on `n`. Each move, `slow` takes one step and `fast` takes two. If `fast` reaches 1 the number is happy. If `fast` meets `slow` anywhere else, they are going round a loop that does not contain 1.

```
2 → 4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 → 4      loop of 8, from 4

move   slow   fast
 1       4     16
 2      16     58
 3      37    145
 4      58     20
 5      89     16
 6     145     58
 7      42    145
 8      20     20   meet, never on 1 → not happy
```

The check for 1 comes before the check for a meeting. A happy sequence ends with both pointers sitting on 1, where `fast == slow` is also true, so the order is what tells the two loops apart. `fast` cannot step over 1, because 1 leads to 1.

**Cost.** Each `getNextNumber` call is O(log n), one pass per digit. After the first step every number is small: an `int` has at most 10 digits, so the next one is at most 10 × 81 = 810, and from there the sequence stays below 1,000. The loop is found within that many moves, so the time is O(log n) in all. Extra space is O(1), against a `HashSet` of seen numbers, which would also work.

## What went wrong first

Nothing in the code: the first version, in [`NOTES.md`](NOTES.md), was right. The time went on the digit arithmetic: how `% 10` gives the last digit, how `/ 10` drops it, and that "next number" means the rule applied (123 → 1 + 4 + 9 = 14), not 123 + 1.

This page was written by Claude on 2026-12-22 from Michael's code and the session notes. Michael to correct.

## Topics used

Fast and slow pointers (Floyd's cycle detection), still unwritten in the [algorithms catalogue](../../../../../../../topics/algorithms.md). The same pointers on a real list are in [Linked List Loop](../linkedlistloop/README.md).
