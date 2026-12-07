---
title: "Remove the Kth Last Node From a Linked List"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Remove the Kth Last Node From a Linked List

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Linked Lists". Plan item W013 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-12-06.

## The problem, in my own words

You get the first node of a singly linked list and a number `k`. Remove the node that is `k`th from the end and return the first node of what is left. The last node is `k = 1`.

```
k = 2                              2nd from the end ──┐
                                                      ▼
before:    6  →  1  →  9  →  4  →  8  →  null         4 is removed

after:     6  →  1  →  9  ───────→  8  →  null
```

Counting from the end is the whole difficulty. A singly linked list can only be walked forwards, and it does not know its own length, so "2nd from the end" cannot be looked up.

Things to ask about: `k` equal to the length (the head is removed, so the answer is a different first node), a single node (the answer is an empty list), `k` larger than the length, an empty list, and `k` of zero or less. The course's page says only that the list has at least one node.

## The signal

To unlink a node you stand on the one before it. Stand there and count the arrows to the last node: it is always exactly `k`.

```
k = 2      6  →  1  →  9  →  4  →  8
                       ▲     ▲
                stand here   remove this
                       9  →  4  →  8          two arrows = k
```

So the question "which node is `k`th from the end?" becomes "which node is `k` arrows behind the last one?". A fixed distance between two positions in a list points at two pointers kept that distance apart.

## Solution

Two versions in [`RemoveKthLastNode`](RemoveKthLastNode.java), with tests in [`RemoveKthLastNodeTest`](../../../../../test/java/learn/challenges/removekthlastnode/RemoveKthLastNodeTest.java) that run every case against both. The node class is [`ListNode`](../linkedlistreversal/ListNode.java) from Linked List Reversal. All the pictures use `6 → 1 → 9 → 4 → 8`.

### 1. Count the length, then walk again

The first walk counts the nodes: `n = 5`. From the front, the `k`th from the end is at index `n − k`.

```
index:     0     1     2     3     4
value:     6  →  1  →  9  →  4  →  8

k = 1  →  index 4        k = 3  →  index 2        k = 5  →  index 0, the head
k = 2  →  index 3        k = 4  →  index 1
```

The second walk goes to that index, keeping the node before it, and links the node before to the node after.

```
k = 2, index 3      6  →  1  →  9  →  4  →  8
                                ▲     ▲
                             before   to remove

                    6  →  1  →  9  ───────→  8
```

Index 0 has no node before it, so the head is its own case: the answer is the list from the second node. A negative index means `k` is larger than the length, and the list is returned as it was.

### 2. Leader and trailer

Carry a stick `k` arrows long down the list, with a pointer at each end. When the front end is on the last node, the back end is on the node before the one to remove, and nobody has counted the length.

Lay the stick down: the leader walks `k` steps from the head while the trailer waits.

```
k = 2      6  →  1  →  9  →  4  →  8  →  null
           ▲           ▲
           trailer     leader
```

Slide it: both move one step at a time until the leader is on the last node.

| Step | Trailer on | Leader on | Gap |
|---|---|---|---|
| after the head start | 6 | 9 | 2 |
| both step | 1 | 4 | 2 |
| both step | 9 | 8, the last node | 2 |

```
           6  →  1  →  9  →  4  →  8  →  null
                       ▲           ▲
                       trailer     leader          unlink the node after the trailer
```

The version in the class does the same thing in one loop with a counter, shifted by one: the leader's head start is `k + 1` and it runs to `null`, not to the last node. The two changes cancel and the trailer ends in the same place.

**The head case.** When `k` is the length, the head start does not fit in the list: the leader runs off the end before the trailer has moved.

```
k = 5      6  →  1  →  9  →  4  →  8  →  null
           ▲                             ▲
           trailer                       leader ran off the end
```

That is how the head case shows itself, and it needs its own answer, because the trailer has no node before the head to stand on. In the one-loop version the pointers alone cannot show it: `k = 4` and `k = 5` both end with the trailer on the head. What tells them apart is the counter, which has counted every node by the time the loop ends and so holds the length. If it equals `k`, the head is removed.

### The two side by side

| | Count, then walk | Leader and trailer |
|---|---|---|
| Time | O(n) | O(n) |
| Extra space | O(1) | O(1) |
| Pointer moves | n, then n − k | n for the leader, about n − k for the trailer |
| Enters the list | twice | once |

"One pass" is not less work: both make about 2n pointer moves. The moves are counted by hand here, not measured. The second version matters when the list cannot be walked twice, for example when it arrives as a stream.

The method with the course's name, `remove_kth_last_node`, calls the leader and trailer version.

### When `k` does not name a node

The course's page gives one constraint, that the list has at least one node, and none on `k`. Both versions return the list unchanged when `k` is zero or less, or larger than the length. The first version gets there through its index arithmetic; the second checks `k` before it starts, because its loop would otherwise walk the trailer to the last node.

## What went wrong first

Three things, over 5 and 6 December 2026.

**The first attempt counted from the front.** It moved a pointer `k` steps from the head and unlinked the node after it, which removes index `k + 1` from the front. It looked right because the example in mind had five nodes and `k = 2`: counting from the front (index `k + 1`) and from the end (index `n − k`) land on the same node whenever `n = 2k + 1`. One example was not enough to tell the two rules apart; `k = 3` on the same list would have.

**An off-by-one in the plan for two loops.** "Walk `n − k` steps, then unlink the node after" stands on the target itself and removes the one after it. Standing on the node before takes `n − k − 1` steps. The final version avoids the question by carrying the node before along with the walk.

**`k` equal to the length, in the leader and trailer version.** It passed every case but that one: on a two-node list with `k = 2` it removed the second node, not the head. The loop ends in the same state for `k = n − 1` and `k = n`, so no check on the pointers could fix it. The first explanation of the leader and trailer (two snapshots and "the gap never changes") did not land; starting from where you have to stand, and counting the arrows from there to the end, did. A hint to "look at the counter" did not land either, and the line was given directly.

This section was written by Claude on 2026-12-06 from the session in which Michael solved the problem. Michael to correct.

## Topics used

Singly linked lists, and two pointers a fixed distance apart. No topic article in this repo covers them yet; the catalogue entry is "Singly linked list" in [data structures](../../../../../../../topics/data-structures.md). The node class is shared with [Linked List Reversal](../linkedlistreversal/README.md).
