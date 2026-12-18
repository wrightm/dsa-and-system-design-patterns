---
title: "Flatten a Multi-Level Linked List"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Flatten a Multi-Level Linked List

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Linked Lists". Plan item W017 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-12-18.

## The problem, in my own words

Each node has a `next` and may have a `child`, the head of another list one level down. Child lists can have children of their own, to any depth. Join everything into one list linked by `next` alone: all of level 1, then all of level 2, then level 3, and so on.

```
Level 1:   1 → 2 → 3 → 4 → 5
               |       |
Level 2:       6 → 7   8 → 9
                   |
Level 3:          10 → 11
                        |
Level 4:                12

Flattened: 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12
```

No `child` pointer is left set afterwards.

## The signal

"Level by level, any depth" rules out a loop per level or a pointer per level. One rule has to work at every depth without knowing which level it is on.

## Solution

[`FlattenMultiLevelList`](FlattenMultiLevelList.java) and its node class [`MultiLevelListNode`](MultiLevelListNode.java), with tests in [`FlattenMultiLevelListTest`](../../../../../test/java/learn/challenges/flattenmultilevellist/FlattenMultiLevelListTest.java).

Keep a `tail` on the last node of the whole list. Walk the list from the head; whenever a node has a child, hang the child list off `tail`, move `tail` to the end of what was just added, and clear the node's `child`. The walk carries on into the nodes it has appended and treats their children the same way, so each level lands after the one above it.

`[ ]` is the walking pointer, `T` the tail:

```
Start: walk tail to the end of level 1
  [1] → 2 → 3 → 4 → 5T

at 2, child 6 → 7: attach after tail, tail to 7
  1 → [2] → 3 → 4 → 5 → 6 → 7T

at 4, child 8 → 9: attach, tail to 9
  1 → 2 → 3 → [4] → 5 → 6 → 7 → 8 → 9T

at 7, child 10 → 11: attach, tail to 11
  ... → 6 → [7] → 8 → 9 → 10 → 11T

at 11, child 12: attach, tail to 12
  ... → 10 → [11] → 12T
```

No recursion and no stack: the walking pointer never needs to come back, because the children are put ahead of it. Each node is passed once by the walk and at most once by `tail`, so O(n) time and O(1) extra space.

Recursion fits the other ordering, where a child list goes straight after its parent (1, 2, 6, 7, 10, 11, 12, 3, …). That is depth first and costs stack as deep as the nesting.

## What went wrong first

Three attempts, all in [`NOTES.md`](NOTES.md):

1. **The tail never moved.** The helper `appendToTail(child, tail)` walked its own `tail` parameter. Java passes the reference by value, so the caller's `tail` stayed on 5 and the second child list was written into `5.next`, cutting off 6 → 7 and everything below it. The result was 1 → 2 → 3 → 4 → 5 → 8 → 9. Fixed by returning the new tail. The test `twoChildrenOnOneLevelKeepBoth` fails on that version.
2. **The child pointers were left set.** The `next` order was right, but the course's judge prints each node's child list too, so 2, 4, 7 and 8 printed the rest of the flat list again. A test that only follows `next` would have passed it; `noChildPointerIsLeftBehind` checks.
3. **An empty list threw** on `tail.next`. Fixed with a guard.

This page was written by Claude on 2026-12-18 from Michael's code and the session notes. Michael to correct.

## Topics used

The singly linked list in [data structures](../../../../../../../topics/data-structures.md), not yet written up. Walking a pointer to the end of a list is the step in [Linked List Intersection](../linkedlistintersection/README.md).
