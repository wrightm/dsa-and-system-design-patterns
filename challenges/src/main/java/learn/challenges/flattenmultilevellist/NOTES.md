# Notes: Flatten a Multi-Level Linked List

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

### 2026-12-17: is the question just to support 3 levels or could it be any number of levels?

Any number. The three levels in the example are only an example; a child list can have children of its own, to any depth, so the solution cannot hard-code a level count or keep one pointer per level. It needs one rule that works at every depth: walking the list, whenever a node has a child, put that child list on the end of the list. Because the walk keeps going until it reaches the true end, it will later pass through the appended level 2 nodes, find their children (level 3) and put those on the end too, and so on. Each level lands after the one above it without the code ever knowing which level it is on. Worked through on a fourth level added to the example (11 has a child 12).

### 2026-12-17: can you do this without recursion?

Yes, and the level-by-level order makes the loop the natural fit. Two pointers: `tail`, first walked to the end of level 1, and `curr`, which walks the list from the head. When `curr` has a child, hang the child list off `tail` and move `tail` along to the end of what was just added; then move `curr` on. `curr` reaches the appended nodes later and treats their children the same way. Each node is passed once by `curr` and at most once by `tail`, so O(n) time and O(1) extra space, with no call stack. Recursion suits the other ordering (a child spliced in straight after its parent, depth first), where it costs stack space as deep as the nesting. Traced by hand on the four-level example (child of 11 is 12): the tail goes 5, 7, 9, 11, 12.

### 2026-12-18: first attempt (wrong turn)

Michael's first version had the right shape (find the tail, walk `curr`, append each child at the tail) but moved the tail inside a helper, `appendToTail(child, tail)`, which walks its own `tail` parameter. Java passes the reference by value, so the caller's `tail` never moved: it stayed on 5. On the four-level example the second child (8 → 9) was then written into `5.next`, cutting off 6 → 7 and with it 10 → 11 → 12; the result was 1 → 2 → 3 → 4 → 5 → 8 → 9. Fix: have the helper return the new tail, or walk the tail inline. Also missing: a guard for an empty list (`tail.next` on a null head throws), and the child pointers were left set after flattening.

### 2026-12-18: second attempt

`appendToTail` now returns the new tail and the caller stores it (`tail = appendToTail(child, tail)`). Traced on the four-level example: tail goes 5, 7, 9, 11, 12 and the result is 1 to 12 in order. Still open at this point: the empty-list guard and clearing `child` after appending.

### 2026-12-18: second attempt failed the judge: output `[[1],[2,[[6],[7,[[10],[11]]],[8,[[11]]],...]],...]`, expected `[[1],[2],...,[11]]`

The `next` order was already right (1 to 11). The judge prints each node's `child` list too, and the child pointers were never cleared, so 2, 4, 7 and 8 printed their old child lists, which are now just the tail of the flat list. That is why 6 to 11 appear more than once. Fix: `curr.child = null` after the child list is appended. The serialiser made a "harmless" leftover visible; a test that walks only `next` would have passed it.

### 2026-12-18: third attempt, correct

Adds the `head == null` guard and `newHead.child = null` once the child list is appended. Correct on the four-level example and on the empty list. O(n) time, O(1) space, no recursion.

## Loose ends

<!-- Things still not understood, claims not yet verified, ideas for the article. -->

- The repo has no `MultiLevelListNode` yet (only `linkedlistreversal/ListNode.java`, which has no `child`). The course's node class needs an equivalent in this folder before the solution compiles here.
- Not yet in the repo: the solution and its tests. The test class is still the scaffold's disabled placeholder.
