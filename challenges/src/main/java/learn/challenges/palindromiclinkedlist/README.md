---
title: "Palindromic Linked List"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Palindromic Linked List

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Linked Lists". Plan item W016 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-12-16.

## The problem, in my own words

Say whether the values in a singly linked list read the same forwards and backwards.

```
1 → 2 → 3 → 2 → 1      yes
1 → 2 → 2 → 1          yes
1 → 2 → 3 → 4          no
```

A single node reads the same both ways. The values are compared as values, not as nodes.

## The signal

Checking a palindrome means comparing the first value with the last, the second with the second last, and so on. A singly linked list can only be walked forwards, so the back half has to be turned round before it can be walked alongside the front half.

## Solution

[`PalindromicLinkedList`](PalindromicLinkedList.java), with tests in [`PalindromicLinkedListTest`](../../../../../test/java/learn/challenges/palindromiclinkedlist/PalindromicLinkedListTest.java). The node class is [`ListNode`](../linkedlistreversal/ListNode.java) from Linked List Reversal.

Three steps, each one an earlier problem:

1. **Find the middle** with fast and slow pointers (the same loop as [Linked List Midpoint](../linkedlistmidpoint/README.md)).
2. **Reverse from the middle to the end** (the loop from [Linked List Reversal](../linkedlistreversal/README.md)).
3. **Walk the front half and the reversed back half together**, comparing values, until the reversed half runs out.

```
1 → 2 → 3 → 2 → 1

1. middle:        slow stops on 3
2. reverse 3 → 2 → 1 to 1 → 2 → 3       (the front still runs 1 → 2 → 3, since 2.next is 3)
3. compare:       front 1  2  3
                  back  1  2  3         all equal → true
```

For an even length the middle is the second of the two middle nodes, so the two halves are the same length. Either way the reversed half is never longer than the front, and the walk stops when it ends:

```
1 → 2 → 2 → 1
middle: the second 2;  reversed: 1 → 2;  compare 1 = 1, 2 = 2 → true
```

Values are compared with `equals`, not `==`: the test `valuesAboveTheIntegerCache` uses numbers above 127, where two equal `Integer`s are different objects.

Time O(n): about n/2 moves to find the middle, n/2 to reverse, n/2 to compare. Extra space O(1).

The method changes the list it is given: the back half is left reversed. Reversing it again before returning would put it back.

## What went wrong first

Nothing is recorded; the solution was written outside the sessions logged in `NOTES.md`. Michael to fill in if there was a wrong turn.

This page was written by Claude on 2026-12-18 from Michael's code. Michael to correct.

## Topics used

Fast and slow pointers and in-place linked list reversal, both still unwritten in the [algorithms catalogue](../../../../../../../topics/algorithms.md), and the singly linked list in [data structures](../../../../../../../topics/data-structures.md).
