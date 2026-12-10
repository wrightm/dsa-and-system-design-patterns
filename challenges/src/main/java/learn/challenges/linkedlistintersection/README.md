---
title: "Linked List Intersection"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Linked List Intersection

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Linked Lists". Plan item W014 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-12-09.

## The problem, in my own words

Two singly linked lists may join: from some node on, they are the same nodes. Return the node where they join, or null if they never do.

```
A:   3  →  7  ↘
                5  →  2  →  9  →  null          answer: the node 5
B:         4  ↗
```

"The same node" means the same object, not an equal value. These two lists both hold a 5, in two different nodes, and do not intersect:

```
A:   3  →  7  →  5  →  null
B:         4  →  5  →  null                     answer: null
```

Once two lists join they cannot split again, because a node has one `next`. Everything after the joining node is shared, and both lists end on the same last node.

Things to ask about: an empty list, one list being the whole tail of the other, and the same list given twice. The course's page gives no constraints.

## The signal

The shared part is at the end of both lists, and the unshared parts at the front can be different lengths. Two pointers started at the two heads and moved together are out of step by exactly that difference in length.

```
A:   3  →  7  →  5  →  2  →  9        2 nodes before the join
B:         4  →  5  →  2  →  9        1 node before the join
```

Anything that makes the two pointers cover the same distance before the join puts them on the joining node at the same moment.

## Solution

Three versions in [`LinkedListIntersection`](LinkedListIntersection.java), with tests in [`LinkedListIntersectionTest`](../../../../../test/java/learn/challenges/linkedlistintersection/LinkedListIntersectionTest.java) that run every case against all three. The node class is [`ListNode`](../linkedlistreversal/ListNode.java) from Linked List Reversal. The pictures use the two lists above; `n` and `m` are their lengths.

### 1. For each node of A, scan B

Take the first node of A and walk all of B looking for that same node. If it is not there, take the second node of A and walk all of B again. The first node of A that is found in B is the join.

```
A's 3:   is it 4? 5? 2? 9?     no
A's 7:   is it 4? 5? 2? 9?     no
A's 5:   is it 4? 5?           yes, the same node
```

No extra memory, and up to `n × m` comparisons.

### 2. Remember every node of A

Walk A once and put each node in a set. Then walk B: the first node of B that is already in the set is the join.

```
set after walking A:   { 3, 7, 5, 2, 9 }       (the nodes, not the numbers)

B's 4:   in the set?   no
B's 5:   in the set?   yes
```

One walk of each list, and a set that holds all of A.

The set must compare nodes by identity. A `HashSet` does that here only because [`ListNode`](../linkedlistreversal/ListNode.java) does not define `equals`, so two nodes are equal only when they are the same object. If the node class compared by value, this version would report the two different 5s in the second picture as an intersection.

### 3. Swap lists at the end

Each pointer walks its own list and then the other one. Pointer A covers A then B; pointer B covers B then A. Both have then covered `n + m` nodes, and the last part of both walks is the shared tail, so they arrive at the join together.

| Step | Pointer A on | Pointer B on |
|---|---|---|
| start | 3 | 4 |
| 1 | 7 | 5 |
| 2 | 5 | 2 |
| 3 | 2 | 9 |
| 4 | 9 | null |
| 5 | null | 3, the head of A |
| 6 | 4, the head of B | 7 |
| 7 | 5 | 5, the same node |

At steps 1 and 2 each pointer is on the node 5, but not at the same time, so the loop goes on. It stops only when both are on one node in the same step.

The version in the class lets a pointer stand on `null` for one step before it moves to the other head. That step is what makes the no-intersection case end: each pointer then covers `n + m + 1` positions, and both are on `null` at the same step, which is the answer.

```
A:  3 → 7 → 5        B:  4 → 5        (no shared nodes)

pointer A:   3   7   5   null   4   5   null
pointer B:   4   5   null   3   7   5   null
                                        ▲ both null: no intersection
```

### The three side by side

| | Scan B for each node | Remember A | Swap at the end |
|---|---|---|---|
| Time | O(n × m) | O(n + m) | O(n + m) |
| Extra space | O(1) | O(n) | O(1) |

The names in the class are `intersectionNM`, `intersection2N` and `intersectionN`. The last two take the same time; what separates them is the set.

The method with the course's name, `linked_list_intersection`, calls the swap version.

### Empty lists

All three return null when either list is empty. None of them needed a line for it: the tests cover both lists empty and each one empty.

## What went wrong first

Nothing is recorded. Michael wrote the three versions away from the session and pasted them in working, so no failed attempt was seen. Michael to fill in if there was one.

This page was written by Claude on 2026-12-09 from the three versions Michael wrote. Michael to correct.

## Topics used

Singly linked lists, two pointers, and a hash set. No topic article in this repo covers linked lists yet; the catalogue entry is "Singly linked list" in [data structures](../../../../../../../topics/data-structures.md). The node class is shared with [Linked List Reversal](../linkedlistreversal/README.md), and the idea of lining up two walks by length is the one in [Remove the Kth Last Node](../removekthlastnode/README.md).
