---
title: "LRU Cache"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# LRU Cache

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Linked Lists". Plan item W015 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-12-10.

## The problem, in my own words

Build a cache that holds at most a fixed number of keys, with two operations. `get(key)` returns the value stored under the key, or -1 if the key is not there. `put(key, value)` stores a value under a key, new or existing. When a put would take the cache over its capacity, the key that was used longest ago is thrown out. A get and a put both count as a use. Both operations should take constant time.

Capacity 2, most recently used on the right:

| Operation | Cache after | Returns | Thrown out |
|---|---|---|---|
| put(1, 10) | 1 | | |
| put(2, 20) | 1, 2 | | |
| get(1) | 2, 1 | 10 | |
| put(3, 30) | 1, 3 | | 2 |
| get(2) | 1, 3 | -1 | |

The get of 1 is what saves it. Without it, the put of 3 would have thrown out 1.

Things to ask about: a capacity of zero, whether an update of an existing key counts as a use (here it does), and whether a get of a missing key changes anything (here it does not).

## The signal

Two questions have to be answered at once, and no single structure answers both.

| | Find a key | Know which was used longest ago | Move a key to "most recent" |
|---|---|---|---|
| Hash map alone | at once | no order, must scan everything | nothing to move |
| Linked list alone | must walk it | at once, it is one end | easy once you are on the node |

Each is fast where the other is slow. "Constant time" for both operations points at using the two together over the same nodes.

## Solution

Two versions, with tests in [`LRUCacheTest`](../../../../../test/java/learn/challenges/lrucache/LRUCacheTest.java) that run every case against both.

### 1. A map of values and a list of keys

[`LRUCacheScan`](LRUCacheScan.java) keeps a `HashMap` from key to value and, beside it, a `java.util.LinkedList` of keys in order of use, least recent first. A use removes the key from the list and adds it at the end. An eviction removes the first key from both.

It gives the right answers. What it gets wrong is the cost. The list does not know where a key sits, so removing it means walking from the front:

```
map:    5 → 50     0 → 100     7 → 70          finds the value at once

list:   [5] ⇄ [0] ⇄ [7]
         ▲
         remove(7) starts here and walks: 5? no. 0? no. 7? yes.
```

With n keys in the cache, a get of a present key takes up to n steps.

This version also depends on the keys being `Integer` objects. `LinkedList` has `remove(Object)` and `remove(int index)`; with an `int` key the same line would remove whatever is at that position.

### 2. A map of nodes in a doubly linked list

[`LRUCache`](LRUCache.java) changes what the map holds. The value moves into a list node, and the map leads to the node:

```
map:    5 ─────┐       0 ─────────┐       7 ───────────────┐
               ▼                  ▼                        ▼
list:   head ⇄ [5: 50] ⇄ [0: 100] ⇄ [7: 70] ⇄ tail
               least recent           most recent
```

The map drops you on the node, and a node you are standing on can be unlinked without walking. `java.util.LinkedList` never hands out its nodes, which is why the class has its own.

**Moving a node to the most recent end** is two steps and six links. For a get of key 0:

```
start:     head ⇄ [5] ⇄ [0] ⇄ [7] ⇄ tail

unlink:    head ⇄ [5] ⇄ [7] ⇄ tail              [0] is out
           the node before points forward past it; the node after points back past it

insert:    head ⇄ [5] ⇄ [7] ⇄ [0] ⇄ tail
           the old last node and [0] point at each other; [0] and the tail point at each other
```

The node before the tail is read after the unlink, not before. If the node being moved is already last, reading first would find the node itself and link it to itself.

**The list is doubly linked** because unlinking needs the node before, and the map has dropped you in the middle with no way to walk back.

**The head and tail are dummy nodes** that hold nothing and are always there, joined to each other in the constructor. Every real node then has a node on both sides, so the unlink and the insert never check for null.

**Each node carries its key.** When the least recent node, `head.next`, is thrown out, its entry in the map has to go too. The map goes from key to node; the only way back from a node to its key is for the node to remember it.

```
capacity 2, after put(1, 10), put(2, 20), put(3, 30):

list:   head ⇄ [2: 20] ⇄ [3: 30] ⇄ tail
map:    2, 3                               key 1 removed with its node
```

### The two side by side

| | Map of values, list of keys | Map of nodes |
|---|---|---|
| get | O(n) | O(1) |
| put | O(n) for an update, O(1) for a new key | O(1) |
| Extra space | O(capacity) | O(capacity) |

The costs are read from the code, not measured.

### A capacity of zero

Neither version handles it, and no test here covers it. From reading the code, the first put fails in both: the first version removes from an empty list, and the second treats the dummy tail as the least recent node.

## What went wrong first

All on 10 December 2026.

**The first version used the JDK's list.** It passed every test and was not constant time, for the reason above. It stays in the repo as the version that is right and too slow.

**The move, with one link of six.** The first attempt at the second version's `get` picked up the right nodes and then set only `tail.prev`. Walking forwards and walking backwards then gave two different lists. A picture of the two steps with the six links listed was enough to finish it.

**The head and tail were never joined.** The first whole class created both dummies and linked neither, so the first put failed on a null. Nine of ten tests failed with the same exception, which hid two more faults behind it.

**A new node without its value.** Fixed in the same round as the dummies.

**The key on the node, in four rounds.** Eviction unlinked the node and left its key in the map, so the map grew past the capacity and a thrown-out key was still answered. The fix went: nothing removed; then `remove(node)`, which compiles because `Map.remove` takes any object and removes nothing because no key equals a node; then `remove(node.val)`, which removes the entry whose key happens to equal the evicted value; then a `key` field on the node. "The node must carry its key" was said three times before it turned into a field. What was missing was the reason: the map only goes one way, and nothing else can say which key a node belongs to.

This section was written by Claude on 2026-12-10 from the session in which Michael solved the problem. Michael to correct.

## Topics used

A hash map and a doubly linked list with dummy head and tail nodes. The published article on the map is [hash map](../../../../../../../data-structures/src/main/java/learn/ds/hashmap/README.md). No topic article in this repo covers linked lists yet; the catalogue entry is "Doubly linked list" in [data structures](../../../../../../../topics/data-structures.md). The JDK's own version of this structure is `LinkedHashMap` in access order, which the tests use as the reference.
