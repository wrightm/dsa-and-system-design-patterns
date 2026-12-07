# Notes: Remove the Kth Last Node From a Linked List

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

### 2026-12-05: why is this wrong.

Asked with his first attempt and the course site's result: the list came back unchanged where the second node should have gone. (The numbers below are Claude's own example, not the course's.)

His attempt, in words: start a pointer at the head, move it forward `k` nodes, then unlink the node after it. If the pointer or the node after it is null, return the list unchanged, with the comment "k > than length of list". A branch for `k == 0` returns the head's next, with the comment "head is to be removed".

What is wrong: the walk counts `k` from the front, and the problem counts `k` from the end. Moving `k` steps from the head and unlinking the next node removes the node at index `k + 1` from the front.

- `[6, 1, 9, 4, 8]`, `k = 4`: the 4th from the end is 1. The pointer moves four steps and lands on 8, the last node. Its next is null, so the "k is too big" check fires and the list comes back unchanged. That is the failure the site showed.
- `[6, 1, 9, 4, 8]`, `k = 2`: the 2nd from the end is 4. The pointer moves two steps to 9 and unlinks 4. Right, by coincidence: counting from the front (index `k + 1`) and from the end (index `n − k`) meet when `n = 2k + 1`, and 5 = 2 × 2 + 1. The example in his own comment had this shape, which is why the code looked right to him.
- `[6, 1, 9, 4, 8]`, `k = 1`: the last node, 8, should go. The pointer moves to 1 and unlinks 9.

Two smaller things Claude pointed out: `k` starts at 1 (the last node is `k = 1`), so `k == 0` is not "remove the head"; the head is removed when `k` equals the length. And "the pointer ran off the end" is not the same as "k is too big" in the correct version: there it is exactly the remove-the-head case.

What Claude offered instead of code: his loop is already the first half of the usual answer. Send a leader `k` steps ahead, then start a second pointer at the head and move both together until the leader is on the last node; the second pointer is then just before the node to remove. Pictures of that walk for `k = 2` and for `k` equal to the length. Whether this resolved it is not recorded yet.

### 2026-12-05: I could also have two loops. 1st find n and then the second just loop n-k; and have my current code. Thats 2n complexity?

In full, in his words: "I could also have two loops. / 1st find n / and then the second just loop n-k; and have my current code. / Thats 2n complexity?"

Yes to both. Counting the length and then walking again is a correct solution, and it is at most 2n steps, which is O(n): constants are dropped, so 2n and n are the same class. Space is O(1).

Two things Claude added:

- The leader and trailer version is not less work. The leader takes n steps and the trailer n − k, so it is about 2n pointer moves as well. "One pass" means the list is entered once, not that fewer steps are taken. The two versions differ in shape, not in cost. Counted by hand, not measured.
- An off-by-one waiting in "loop n − k and have my current code". His code moves the pointer and then unlinks the node after it. With `[6, 1, 9, 4, 8]` and `k = 2`, the target is 4 at index n − k = 3. Moving 3 steps lands on 4 itself, and unlinking the node after it removes 8. To stand on the node before the target the walk is n − k − 1 steps. And when k = n that is −1 steps: the head case again, with no node before it.

### 2026-12-05: I am not sure how the leader and target works can you talk through it?

("target" read as "trailer".) Claude's first picture of the leader and trailer, two snapshots with "the gap never changes", had not landed. Second try, with a different picture:

- Start from the end, not the start: where must a pointer stand to unlink the kth from the end? On the node before it. Counting arrows from there to the last node gives exactly `k`, for every list and every `k`. With `[6, 1, 9, 4, 8]` and `k = 2`: stand on 9, and 9 → 4 → 8 is two arrows.
- So the job becomes: get two pointers `k` arrows apart with the front one on the last node. The back one is then in the right place without anyone knowing the length.
- A stick `k` arrows long, carried along the list: the head start is laying the stick down from the head; walking both pointers one step at a time is sliding it; it stops when its front end is on the last node.
- Every step written out as a table for `k = 2` (head start of 2, then 2 slides), and for `k = 5`, where the head start runs the leader off the end before any slide, which is how the head case shows itself.

Whether this resolved it is not recorded yet.

Follow-up, 2026-12-06: he pasted a leader and trailer version with the site's result, 4 of 9 tests passed, failing on a two-node list with `k = 2` (the head should go and the second node went). No question in words; the paste was the question.

His version, in words: one loop that runs until the leader is null, with a counter. While the counter is at most `k` only the leader moves; after that both move. Then, if the trailer's next is null return null, otherwise unlink the node after the trailer.

What is right: for every `k` smaller than the length it is correct. The leader gets a head start of `k + 1`, not `k`, and runs to null, not to the last node; the two changes cancel, and the trailer ends on the node before the target. The single-node list is right too, through the "return null" line.

What is wrong: `k` equal to the length. Traced by hand with `[6, 1]`:

- `k = 1`: the leader moves alone twice and is null; the trailer never moves and is on 6. Unlink the node after it: 1 goes. Right.
- `k = 2`: the leader moves alone twice and is null (it would have taken a third step alone, but the list ended); the trailer never moves and is on 6. Unlink the node after it: 1 goes. Wrong: 6 should go.

The two runs end in the same state, so nothing after the loop can tell them apart from the pointers. A head start of `k + 1` only fits when `k + 1` is at most the length; when `k` is the length the list is one node too short for it and the loop ends without noticing. What does tell them apart is the counter: when the loop ends it has counted every node, so it is the length. Claude pointed at that and left the line to him.

Also said: an empty list throws on `trailing.next`, and the "return null" line is only right because the one case that reaches it is a single node.

### 2026-12-06: what do I need to change in the code I do not follow

Asked after the two identical trace tables and the hint "look at `count` when the loop ends". The hint did not land: it asked him to make the step from "count is the length" to a line of code, and he asked for the change itself. So Claude gave it: one check after the loop and before the unlink, "if `count` equals `k`, the head is the node to remove, so return `head.next`", in place of the `trailing.next == null` check, which it makes unnecessary (a single node with `k = 1` is the same case and `head.next` is null).

Shown with one list of three and every `k`: what the loop leaves behind (trailer's position and `count`), and what the answer should be. `k = 1` and `k = 2` need the unlink after the trailer; `k = 3` needs the head removed, and it is the only row where `count` equals `k`.

Checked outside the repo before saying it: his loop with that one change, against every list length 1 to 8 and every `k` from 1 to the length, 36 runs, 0 wrong. Not a test in the repo yet.

Follow-up, 2026-12-06: he pasted two finished versions with no message, `removeKthLastNode2n` (count the length, then walk with the node before carried along) and `removeKthLastNodeN` (his one-loop leader and trailer with the `count == k` line, plus a `k > count` check of his own). Both pass all twelve cases here, 36 tests with the public method.

### 2026-12-06: lets fix [k = 0 and the dead check] can you read the example to understand the constraints

He quoted the two points from the hand-over: `k = 0` unhandled with the two versions disagreeing, and the `trailing.next == null` check that looked dead.

Claude read the course's page in the browser. Its one constraint is that the list has at least one node. It says nothing about `k`, and the example is a picture that the page text does not carry, so it was not read. So the page does not settle `k` of zero or less; the choice made here is to return the list unchanged, the same as for `k` larger than the length.

What changed, by Claude at his request:

- Three tests first: `k = 0`, `k = -1`, and `k = 0` on an empty list. Six of the nine runs failed, all in the leader and trailer version (and the public method that calls it): `k = 0` returned `null` for a three-node list, and the other two threw `NullPointerException`. So the earlier claim "by reading" was right for `k = 0` and the count-first version already passed all three.
- `removeKthLastNodeN` now starts with "if `k` is zero or less, return the head".
- The `trailing.next == null` check is removed. Why it was dead: for `k` from 1 to `n - 1` the trailer stops at index `n - k - 1`, which is at most `n - 2`, so it always has a next node; `k = n` and `k > n` have already returned.

### 2026-12-06: what about my weekend plan can we read the PR

Follow-up the same day, after Claude took "the PR" to mean an upstream pull request: "I was more meaning the PR for" the course's lesson page for this problem. So: read the course's own write-up and compare it with his two versions. A wrong turn worth keeping: "PR" here meant the course's page, not a pull request.

Claude read the page in the browser and described it in its own words; none of its text, picture or code is copied here.

How the course does it, against his:

- It names the count-first idea as the naive one and gives the same step count he had to correct, `n - k - 1`, to stand on the node before. His first version is that idea.
- Its main version is the leader and trailer with a gap of `k`, as in the page's stick picture here. The difference from his is the head case. The course puts an extra node in front of the head and starts both pointers on it, so the head has a node before it like every other node and needs no check. His version starts both on the head and uses the counter (`count == k`) to spot the head case afterwards.
- Traced by hand with `[6, 1]`, `k = 2`, the case that failed for him: extra node `D → 6 → 1`. The leader takes 2 steps and is on 1, the last node, so the both-move loop never runs. The trailer is still on `D`. Unlink the node after `D`: 6 goes. Return what `D` points at: 1. Right, with no special case.
- For `k` larger than the length it returns the list unchanged, which is the choice already made here. It has no check for `k` of zero or less.
- By reading, not run: its head start does not check for the end of the list on each step, so the "larger than the length" check only catches `k` exactly one more than the length; a larger `k` would step past null before the check.
- It gives O(n) time and O(1) space, as here.

## Loose ends

<!-- Things still not understood, claims not yet verified, ideas for the article. -->
- The page's problem, signal and solution sections are Claude's draft of 2026-12-06, in new wording with an example of its own (`6 → 1 → 9 → 4 → 8`). Michael to read it and put it in his own words.
- "What went wrong first" is Claude's account of the session, for Michael to correct.
- The two versions were brought in on 2026-12-06 as pasted, and Spotless reformatted them. Two comments in them quoted example lists from the course's page; Claude replaced the numbers with this page's own (`[6,1,9,4,8]` and `[6,1]`) because the course's examples stay out of the repo. Nothing else in his methods was changed.
- The public method `remove_kth_last_node` is Claude's line: the name and signature are from his first paste, and it calls `removeKthLastNodeN`. Which version he submitted is not recorded.
- `ListNode` is imported from the Linked List Reversal package, so the two challenges share it. A shared home for it would be cleaner once a third problem needs it.
- Whether the course's site accepted either version is not recorded. The last result seen was 4 of 9 for the attempt before the `count == k` line. The "Solved" date is the day the tests here passed.
- The tests are Claude's: fifteen cases against the public method and both versions, one of which runs every `k` for every length from 1 to 8.
- "About 2n pointer moves for both" is counted by hand, not measured.
- "Return the list unchanged" for a `k` that names no node is a choice made here on 2026-12-06. The course's own write-up does the same for `k` larger than the length and says nothing on `k` of zero or less. The site's tests were not run against this version.
- The claim that the course's version fails for `k` two or more past the length is from reading its code, not from running it.
- The dummy-node version is not written or tested in this repo. It would be a third version for the tests if Michael writes it.
- The `k <= 0` guard and its comment in `removeKthLastNodeN`, and the removal of the `trailing.next == null` check, are Claude's edits at Michael's request ("lets fix").
