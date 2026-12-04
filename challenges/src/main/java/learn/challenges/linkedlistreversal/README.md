---
title: "Linked List Reversal"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Linked List Reversal

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Linked Lists". Plan item W012 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-12-03.

## The problem, in my own words

You get the first node of a singly linked list. Turn every arrow round, so the last node becomes the first, and return the new first node.

```
before:   3 → 8 → 5 → 2 → null
          ▲
          head

after:    3 ← 8 ← 5 ← 2            read from the new head:  2 → 5 → 8 → 3 → null
          │           ▲
          ▼           new head
          null
```

No new nodes are made. The same four nodes are there afterwards; only the `next` of each one has changed. The old head ends up last, so its `next` has to become `null`.

Things to ask about: an empty list (the answer is `null`), a single node (it is its own reversal), and how long the list can be, which decides whether recursion is safe.

## The signal

A node in a singly linked list knows the node after it and nothing about the one before it. Reversing means each node has to point at the one before, so that node has to be remembered from the step before. And the moment a node's arrow is turned round, the way forward is lost unless it was saved first.

So the whole problem is: before you overwrite a `next`, save what it pointed at.

## Solution

Two versions, in [`LinkedListReversal`](LinkedListReversal.java), with [`ListNode`](ListNode.java) as the node. The tests are in [`LinkedListReversalTest`](../../../../../test/java/learn/challenges/linkedlistreversal/LinkedListReversalTest.java) and run every case against both.

### 1. A loop with three names

Walk the list once, keeping three names:

- `prev`: the part already reversed (starts as `null`);
- `current`: the node being turned round;
- `next`: the rest of the list, saved before the arrow is overwritten.

Each step does four things in this order: save `next`, point `current` back at `prev`, move `prev` up to `current`, move `current` up to `next`.

```
start     null    3 → 8 → 5 → 2 → null
          prev    current

step 1    null ← 3    8 → 5 → 2 → null
                 prev current

step 2    null ← 3 ← 8    5 → 2 → null
                     prev current

step 3    null ← 3 ← 8 ← 5    2 → null
                         prev current

step 4    null ← 3 ← 8 ← 5 ← 2    null
                             prev current      current is null: stop, return prev
```

The same walk as a table:

| Step | Saved `next` | Arrow turned | `prev` after | `current` after |
|---|---|---|---|---|
| 1 | 8 | 3 → null | 3 | 8 |
| 2 | 5 | 8 → 3 | 8 | 5 |
| 3 | 2 | 5 → 8 | 5 | 2 |
| 4 | null | 2 → 5 | 2 | null |

What stays true at every step: everything behind `prev` is already reversed, and everything from `current` on is untouched. When `current` runs off the end, `prev` is the new head.

Why the order matters, on step 1. If the arrow is turned before the rest is saved, the rest of the list cannot be reached:

```
turn first:    null ← 3     8 → 5 → 2 → null
                      ▲     ▲
                      │     nothing points here any more
                      current.next is now null
```

An empty list never enters the loop and returns `prev`, which is still `null`. A single node goes round once and comes back pointing at `null`.

Time O(n): each node is visited once. Space O(1): three names, whatever the length.

### 2. Recursion

Trust the call to reverse everything after the head, then attach the head at the end.

```
reverse(3 → 8 → 5 → 2)

going down, nothing changes:
  reverse(3 → …)  calls  reverse(8 → …)  calls  reverse(5 → …)  calls  reverse(2)
                                                                       2 has no next:
                                                                       it is the new head

coming back up, one arrow is turned per call:

  in reverse(5):   3 → 8 → 5 → 2      5's next is 2.  Make 2 point at 5, then cut 5's own arrow.
                   3 → 8 → 5 ← 2
                           │
                           ▼
                           null

  in reverse(8):   3 → 8 ← 5 ← 2      8's next is still 5.  Make 5 point at 8, cut 8's arrow.
                       │
                       ▼
                       null

  in reverse(3):   3 ← 8 ← 5 ← 2      Make 8 point at 3, cut 3's arrow.
                   │
                   ▼
                   null
```

Two details carry it:

- **The head's `next` is still its old neighbour** after the rest has been reversed, and that neighbour is now the last node of the reversed part. So "the node after me" is exactly where the head has to be attached.
- **Cutting the head's own arrow** is what stops a loop. Without it, 5 and 2 would point at each other. For every node but the original head the next call up overwrites that `null`; for the original head it stays, and that is the end of the list.

The new head, 2, is found at the bottom and passed back up unchanged through every call.

Time O(n). Space O(n): one stack frame per node, held until the bottom is reached. That is the cost of this version, and it is a real limit: with a million nodes the recursive version throws `StackOverflowError` on this build, and the loop reverses the same list (both are tests).

### The two side by side

| | Loop | Recursion |
|---|---|---|
| Time | O(n) | O(n) |
| Extra space | O(1) | O(n) on the call stack |
| Arrows turned | on the way forward | on the way back |
| A million nodes | fine | `StackOverflowError` |

The method with the course's name, `linked_list_reversal`, is the recursive one. `linked_list_reversal2` is the loop.

## What went wrong first

Not recorded. Both versions were pasted finished on 2026-12-03, with no questions and no earlier attempts, so nothing is known here about wrong turns on the way. Michael to fill in, or to write "nothing".

This page's problem, signal and solution sections were drafted by Claude on 2026-12-03 from the two pasted versions. Michael to put them in his own words.

## Topics used

Singly linked lists. No topic article in this repo covers them yet; the catalogue entries are "Singly linked list" in [data structures](../../../../../../../topics/data-structures.md) and "In-place linked list reversal" in [algorithms](../../../../../../../topics/algorithms.md).
