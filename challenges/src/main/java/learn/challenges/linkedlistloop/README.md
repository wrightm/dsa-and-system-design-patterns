---
title: "Linked List Loop"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Linked List Loop

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Fast and Slow Pointers". Plan item W018 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-12-18.

## The problem, in my own words

Say whether a singly linked list has a loop: whether following `next` ever comes back to a node already passed, instead of reaching `null`.

```
1 → 2 → 3 → 4 → 5 → 6
        ↑           |
        └───────────┘          6.next is 3: a loop

1 → 2 → 3 → null               no loop
```

A loop means the same node, not an equal value. `1 → 1` is two different nodes and has no loop.

## The signal

A walk round a loop never ends, so "walk until null" cannot answer it. Either remember where you have been, or send two walkers at different speeds: on a loop the fast one must come round behind the slow one and catch it.

## Solution

Two versions in [`LinkedListLoop`](LinkedListLoop.java), with tests in [`LinkedListLoopTest`](../../../../../test/java/learn/challenges/linkedlistloop/LinkedListLoopTest.java) that run every case against both and the public method. The node class is [`ListNode`](../linkedlistreversal/ListNode.java) from Linked List Reversal.

### 1. Fast and slow pointers (`fastSlow`)

Both start at the head. Each step `slow` moves one node and `fast` two; then compare. If they ever stand on the same node there is a loop. If `fast` reaches the end there is not.

```
lead-in t = 2 (1, 2),  loop c = 4 (3, 4, 5, 6),  n = 6

start   slow = 1   fast = 1
move 1  slow = 2   fast = 3
move 2  slow = 3   fast = 5    slow is on the loop; fast is 2 behind it (5 → 6 → 3)
move 3  slow = 4   fast = 3    1 behind
move 4  slow = 5   fast = 5    meet → true
```

**Why O(n).** With no loop, `fast` reaches the end in about n/2 moves. With a loop, `slow` reaches it after the t nodes of the lead-in, with `fast` already on it. From then on the gap `fast` has to close shrinks by exactly one each move (it goes 2, `slow` goes 1), and it starts below c, so they meet within c moves: at most t + c = n moves in all. Because the gap falls by one and never two, `fast` cannot jump over `slow`. Extra space O(1).

### 2. A set of visited nodes (`hashSetSolution`)

Walk the list adding each node to a `HashSet`; if the next node is already in the set, there is a loop. O(n) time, O(n) extra space.

The set compares nodes by identity only because `ListNode` does not override `equals`. With a node class that compared values, `1 → 1` would be reported as a loop; the test `equalValuesInDifferentNodes` covers it.

The public method `linked_list_loop` calls this version.

## What went wrong first

The first fast and slow version, in [`NOTES.md`](NOTES.md), had two bugs:

1. **It compared before moving.** Both pointers start on the head, so `slow == fast` held at once and every non-empty list was reported as a loop.
2. **The loop condition used `||`.** On an empty list `fast != null` is false, so it went on to read `fast.next` and threw; on a list with no loop the condition stayed true until `fast.next.next` threw. It needs `&&`.

The working version kept a third check, `fast.next.next != null`. It is not needed but does no harm: on a loop no `next` is null, and without one it only stops the walk a step sooner.

This page was written by Claude on 2026-12-18 from Michael's code and the session notes. Michael to correct.

## Topics used

Fast and slow pointers (Floyd's cycle detection), still unwritten in the [algorithms catalogue](../../../../../../../topics/algorithms.md), and a hash set. The identity point is the same one as in [Linked List Intersection](../linkedlistintersection/README.md).
