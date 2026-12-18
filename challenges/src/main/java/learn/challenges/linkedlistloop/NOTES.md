# Notes: Linked List Loop

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

### 2026-12-18: first attempt (wrong turn)

Fast and slow pointers, but two bugs. The loop condition joined its checks with `||` (`fast != null || fast.next != null || fast.next.next != null`): on an empty list `fast != null` is false, so it goes on to `fast.next` and throws; on a list with no loop the condition stays true and `fast.next.next` throws at the end. It needs `&&`, and only `fast != null && fast.next != null`, because the body moves `fast` by two and that is all it reads. Second, `slow == fast` was compared before either pointer moved: both start on `head`, so every non-empty list returned true at once (traced on 1 → 2 → 3, no loop). Move both, then compare.

### 2026-12-18: second attempt, correct

Move first, then compare; checks joined with `&&`. The third check (`fast.next.next != null`) was kept. It is not needed but does no harm: in a list with a loop no `next` is ever null, and in a list without one it only stops the walk one step sooner, and the answer is false either way. Traced on an empty list (false), one node (false), one node pointing at itself (true at once), `1 → 2 → 3` (false) and `1 → 2 → 3 → 4 → 2` (true after three moves). O(n) time, O(1) space.

### 2026-12-18: why is this o(n) ?

Count the moves, since each costs O(1). No loop: `fast` moves two a time and hits the end after about n/2 moves. Loop: split the n nodes into a lead-in of t nodes before the loop and a loop of c nodes (n = t + c). After t moves `slow` reaches the loop, and `fast` is already somewhere on it. From then on, think of `fast` as chasing `slow` round the loop: each move `fast` goes 2 and `slow` goes 1, so the distance `fast` still has to close shrinks by exactly 1. That distance is less than c, so they meet within c more moves, and can't jump past each other because the gap falls by one, not two. Total at most t + c = n moves. Worked on `1 → 2 → 3 → 4 → 5 → 6 → back to 3` (t = 2, c = 4): `slow` reaches 3 after 2 moves with `fast` on 5, two behind; gap 2, then 1, then they meet on 5 after 4 moves, under n = 6.

### 2026-12-18: (a second version pasted, no words): a `HashSet` of visited nodes

`hashSetSolution` adds each node, moves on, and returns true when the next node is already in the set. Correct: traced on an empty list, one node, one node pointing at itself, `1 → 2 → 3` and `1 → 2 → 3 → 4 → 2`; at the end of a list with no loop it asks the set about `null`, which `HashSet` allows. O(n) time but O(n) space, against O(1) for fast and slow. `Set.add` returns false when the node is already there, so add and check can be one step. As in W014, it is right only because `ListNode` does not override `equals` (checked: `linkedlistreversal/ListNode.java` does not), so the set compares by identity; with a value-based `equals`, `1 → 1` would be reported as a loop. The public method now calls this version rather than `fastSlow`.

## Loose ends

<!-- Things still not understood, claims not yet verified, ideas for the article. -->

- The solution and its tests are not in the repo yet; the test class is still the scaffold's disabled placeholder.
- `ListNode` lives in `linkedlistreversal/`. Import it or add one here; either way it must not override `equals`, or the `HashSet` version breaks.
- Not yet verified here: the course site's own `ListNode` and whether it accepted both versions.
