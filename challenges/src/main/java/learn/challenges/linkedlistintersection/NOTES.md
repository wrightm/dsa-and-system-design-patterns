# Notes: Linked List Intersection

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

### 2026-12-09: Can we go back to the byte byte go code https://bytebytego.com/exercises/coding-patterns/linked-lists/linked-list-intersection

Asked after three days on the weekend plan's Lucene set-up. This is plan item W014, the first unticked practice item.

Claude read the exercise page (statement and starter code only; nothing was run or submitted) and put the problem in its own words with its own example:

- Two singly linked lists may join: from some node on, they are the same nodes, not just equal values. Return the node where they join, or null if they never do.
- Same node means the same object. Two different nodes that both hold 7 are not an intersection.
- Example of Claude's: A is `3 → 7 → 5 → 2 → 9`, B is `4 → 5 → 2 → 9`, where the `5`, `2` and `9` are shared nodes. The answer is the node 5.
- The site describes each test with two numbers: how many nodes to skip in A and in B to reach the joining node. For no intersection, each number is the whole length of its list.

The walk-through offered, without code: start from the approach that costs most (for each node of A, scan all of B), then two ways to get to one pass over each list. One remembers every node of A in a set. The other is the idea from W013 again: count both lengths, move the longer list's pointer ahead by the difference, then walk both together until they are the same node.

### 2026-12-09: (three versions pasted, no words)

He pasted three working methods: `intersectionN` (each pointer walks its own list, then the other), `intersectionNM` (nested loops) and `intersection2N` (a `HashSet` of A's nodes). He did not write the version Claude had suggested starting with, counting both lengths and skipping the difference; the swap version does the same lining-up without counting.

What Claude did with them: put them in `LinkedListIntersection.java` unchanged apart from formatting and one keyword. They were `private static`; `private` was dropped so the tests in the same package can call each version. The public method with the course's name is Claude's line and calls the swap version. Claude wrote the tests: 10 cases run against 4 entry points, 40 tests, all passing first time.

What Claude pointed out:

- The names say `N` and `2N`, but both take about `n + m` steps. The difference between them is space: the set holds all of A.
- The `HashSet` version is right only because `ListNode` has no `equals`. With a node class that compares by value it would match two different nodes holding the same number. An identity set would not depend on that.
- The swap version's no-intersection case works because a pointer rests on `null` for one step before swapping, so both reach `null` together after `n + m + 1` positions.

## Loose ends

- Whether the course's site accepted any of the three is not known here.
- The lengths-and-difference version is not written. Optional.


- The starter code's parameter list was cut off in the page text Claude read. The method is `public static ListNode<Integer> linked_list_intersection(...)`; the parameters are assumed to be the two heads, as in the test-case fields `head_A` and `head_B`.
- The page gives no constraints (lengths, whether either list can be empty). Decide here what an empty list returns and test it.
