# Notes: LRU Cache

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

### 2026-12-10: lets pause L002 and move back to the coding challenges

The next unticked practice item is W015, LRU Cache (Hard), the third of the five Linked Lists problems. Claude did not open the course's page this time; the problem below is the standard one, in Claude's words, with Claude's example.

The problem: a cache with a fixed capacity and two operations. `get(key)` returns the value, or -1 if the key is not there. `put(key, value)` adds or updates. When a put would take the cache over capacity, the key used longest ago is thrown out first. Both a get and a put count as a use. Both operations should take constant time.

Claude's example, capacity 2: put(1, 10), put(2, 20), get(1), put(3, 30). The get makes key 1 the most recent, so the put of 3 throws out key 2.

Claude walked through why one structure is not enough (a map finds a key at once but has no order; a list has order but finding a key means walking it), and left him three things to work out: what the map's values should be, why the list has to be doubly linked, and what a node must carry so that the map entry can be removed on eviction.

### 2026-12-10: (first version pasted, no words)

A `HashMap` from key to value, and beside it a `java.util.LinkedList<Integer>` of keys in order of use, least recent first. On every use the key is removed from the list and added at the end; on eviction the first key is removed from both.

What Claude found:

- It gives the right answers. Claude saved it as `LRUCacheScan` (the name is Claude's; the paste called it `LRUCache`) and wrote `LRUCacheTest`: 10 tests, all passing, one of them 2,000 random operations at each capacity from 1 to 5 compared with a `LinkedHashMap` in access order.
- It is not constant time. `keysLastUsed.remove(key)` is `LinkedList.remove(Object)`, which walks the list from the front until it finds an equal element. Every get of a present key and every update costs up to the number of keys in the cache. The map knows the value at once but nothing tells the list where the key sits.
- It works at all only because the keys are `Integer`. With an `int` key the same line would call `remove(int index)` and remove whatever is at that position. A test with key 0 at a position other than 0 is in the test class for whichever version comes next.
- A capacity of 0 throws `NoSuchElementException` on the first put, from `removeFirst` on an empty list. Whether the course allows 0 is not known.
- The two branches of the inner `if` end in the same two lines.

This is the version that fails for the article: right answers, wrong cost. The missing piece is what Claude's first question pointed at: the map should lead to the key's place in the list, not to the value.

### 2026-12-10: (a `get` for the second version pasted, unfinished, no words)

The map now holds nodes (`ListNode<Integer>` with `val`, `prev` and `next`), and there is a `tail`. The method finds the node, reads its two neighbours and the node before the tail into local variables, and then makes one change: `tail.prev = node`. It returns `node.val`.

What Claude said: the right things are picked up and only one of six links is set. Moving a node to the most recent end is two steps. Unlink: the node before points forward past it, and the node after points back past it (2 links). Insert before the tail: the old last node and the node point at each other, and the node and the tail point at each other (4 links). After the paste's one change, the tail points back at the node while everything else still describes the old order, so walking forwards and walking backwards give different lists. Claude also asked whether the node carries its key, because eviction needs it to remove the map entry, and suggested the two steps become two helper methods so `put` can use them too. The rest of the class was not pasted, so nothing was compiled or run.

### 2026-12-10: (the same `get`, finished, no words)

All six links are now set, in the right order: the two neighbours are joined past the node, then `tail.prev` is read, then the node is joined to the old last node and to the tail. Reading `tail.prev` after the unlink is what makes a get of the node that is already last work without a special case. Claude read it and found nothing wrong; it was not compiled or run, because the node class, the constructor and `put` have not been pasted. It relies on a dummy head and a dummy tail, since it uses `node.prev` and `node.next` without a null check. One explanation, the picture of two steps with the six links listed, was enough.

### 2026-12-10: (the whole second version pasted, no words)

A private node class with `val`, `next` and `prev`, dummy `head` and `tail` fields, a map from key to node, and the two helpers Claude suggested: `addtoTail` (the four insert links) and `addToEnd` (unlink, then `addtoTail`).

Claude saved it as `LRUCache.java` and ran it through the same tests as the first version: 20 run, 9 failed, all 9 in this version and all with the same `NullPointerException` on the first `put`. Only the test that never puts anything passes. Three faults, in the order they would show:

1. `head` and `tail` are created but never joined. `tail.prev` is null, so the first `addtoTail` fails on `tailPrev.next`. The constructor needs `head.next = tail` and `tail.prev = head`. This is the only one the run showed; the next two are from reading, hidden behind it.
2. A new node is never given its value. Both new-key branches make a node and put it in the map without setting `val`, so a later get would return null.
3. Eviction unlinks the least recent node from the list but leaves its key in the map, and it cannot do otherwise because the node does not carry its key. The map would keep growing past capacity, so `size() == capacity` would be true once and never again, and a get of an evicted key would find the dead node and relink it.

Smaller: `keyValues.put(key, node)` in the update branch puts back the node that was just read; the node class is generic and an inner class when it only ever holds `Integer` and never uses the cache it sits in; the two new-key branches still end in the same three lines; the helper names `addToEnd` and `addtoTail` say the same thing while one of them also unlinks.

The class and its line in the test are on disk, not committed, because they fail the build.

### 2026-12-10: (the second version pasted again, no words)

Two of the three faults are fixed: the constructor joins `head` and `tail`, and a new node is given its value. The third is as it was: the node has no key and eviction does not touch the map. Claude applied the two changes to `LRUCache.java` and reran: 20 run, 7 failed, all in this version (it was 9). Every failing test is one that puts more keys than the capacity; the simplest reads `get(1)` after key 1 should have been thrown out and gets 10, not -1. The three that pass never go over capacity. Still on disk, not committed.

### 2026-12-10: (the second version pasted a third time, no words)

One line added to the full-cache branch: `keyValues.remove(head.next)`. It passes the node where the map wants the key. It compiles, because `Map.remove` takes any `Object`, and it removes nothing, because no key in the map is equal to a node. The node still has no `key` field. Rerun: 20 run, 7 failed, the same 7.

This is the second time "the node must carry its key" did not turn into code: the table of three changes in the last answer was read as "remove the node from the map". A wrong turn worth keeping: the map goes from key to node, and there is no way back from a node to its key unless the node stores it. Claude gave the three lines directly this time.

### 2026-12-10: (the second version pasted a fourth time, no words)

The remove line is now `keyValues.remove(head.next.val)`: it passes the node's value where the map wants the key. The node still has no `key` field. This may have been written before Claude's last answer, with the three exact lines, was read. Rerun: 20 run, 7 failed, the same 7.

It is worse than removing nothing. With capacity 2 and put(1, 2), put(2, 20), put(3, 30), the node thrown out belongs to key 1 and holds the value 2, so the map entry removed is key 2, which is still in the list. Traced by hand, not run. In the tests the values (10, 20, 30) are never also keys, so there the line removes nothing.

### 2026-12-10: (the second version pasted a fifth time, no words)

The node has a `key` field, new nodes are given their key, and eviction removes `head.next.key` from the map. Saved as pasted, less two imports the class does not use (`List`, `LinkedList`). All tests pass: 20 run, 0 failed, 10 cases against each version, including 2,000 random operations at each capacity from 1 to 5 compared with a `LinkedHashMap` in access order. W015 done.

Left as he wrote it, for him to tidy or not: `node.key = key` and `keyValues.put(key, node)` in the update branch set what is already set; the two new-key branches end in the same four lines; `addToEnd` and `addtoTail` have near-identical names while one also unlinks; the node class is generic with `key` and `val` sharing one type, and an inner class where a static one would do.

## Loose ends

- The course's starter code (class name, method names, parameter types) was not read. Check it against the page before the class is named.
- Whether the course's page gives constraints is not known here.
- Whether the course's site accepted the final version is not known here.
- A capacity of 0 fails on the first put in both versions, from reading the code; no test covers it.

<!-- Things still not understood, claims not yet verified, ideas for the article. -->
