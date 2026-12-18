---
title: "Linked List Midpoint"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Linked List Midpoint

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Fast and Slow Pointers" ([the exercise](https://bytebytego.com/courses/coding-patterns/fast-and-slow-pointers/linked-list-midpoint)). Plan item W019 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-12-18.

## The problem, in my own words

Return the middle node of a singly linked list. When the length is even there are two middles; return the second.

```
1 → 2 → 3 → 4 → 5      the node 3
1 → 2 → 3 → 4          the node 3 (the second of 2 and 3)
```

## The signal

The middle is half the length away, and the length is not known without a walk. A pointer moving twice as fast as another has covered the whole list when the slow one has covered half.

## Solution

[`LinkedListMidpoint`](LinkedListMidpoint.java), with tests in [`LinkedListMidpointTest`](../../../../../test/java/learn/challenges/linkedlistmidpoint/LinkedListMidpointTest.java). The node class is [`ListNode`](../linkedlistreversal/ListNode.java) from Linked List Reversal.

`slow` moves one node and `fast` two, while `fast` and `fast.next` are both there; then `slow` is the middle.

```
1 → 2 → 3 → 4 → 5    slow 1 → 2 → 3,  fast 1 → 3 → 5 (5.next is null, stop)   → 3
1 → 2 → 3 → 4        slow 1 → 2 → 3,  fast 1 → 3 → null                         → 3
```

The loop condition decides which middle an even list gives:

| Loop condition | `1 → 2 → 3 → 4` gives |
|---|---|
| `fast != null && fast.next != null` (this one) | 3, the second middle |
| `fast.next != null && fast.next.next != null` | 2, the first middle |

About n/2 moves, so O(n) time and O(1) space, in one pass. Counting the nodes and then walking n/2 of them is also O(n) but takes two passes.

The same loop finds the middle in [Palindromic Linked List](../palindromiclinkedlist/README.md).

## What went wrong first

Nothing: it was right first time.

This page was written by Claude on 2026-12-18 from Michael's code. Michael to correct.

## Topics used

Fast and slow pointers, still unwritten in the [algorithms catalogue](../../../../../../../topics/algorithms.md).
