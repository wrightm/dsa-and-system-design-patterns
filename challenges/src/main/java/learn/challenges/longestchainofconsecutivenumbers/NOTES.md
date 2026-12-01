# Notes: Longest Chain of Consecutive Numbers

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

### 2026-11-30: I am not sure about the next step can you explain this more to be visual with an example without writing the code

Where he was: two working versions on the course's site. One sorts first. The other puts the numbers in a hash set and, from every number, walks up while the next value is in the set. He had named the second one `bruteForce`. Claude had asked "what one lookup tells you whether `x` is the first number of its chain?" and that question did not land.

What Claude showed instead, with `[9, 1, 4, 7, 3, 2, 8]`: lay the values on a number line, so the chains are `1 2 3 4` and `7 8 9` with gaps at 5 and 6. His version starts a walk at every number, so `1 2 3 4` is walked from 1, again from 2, from 3 and from 4: 3 + 2 + 1 + 0 steps for one chain. Then look left of each number. Only 1 and 7 have nothing immediately to their left, and those are the only walks that can give a new answer; a walk from 3 is always the tail of the walk from 1. Starting only where the left neighbour is missing, each number is stepped onto once.

Follow-up, same day: "I love this explanation can you add it to the readme or notes and do it for the other steps. keep the visualisations coming". So the number line did land. Claude then drafted the page's problem, signal and solution sections with a picture for each of four versions: scanning the array for every lookup, sorting first (a row of gaps between neighbours), the hash set walked from every number (the staircase), and walking only from left edges, plus one for repeated values (loop over the array against loop over the set). No solution code is in the page.

Follow-up, same day: he pasted his third version, with the look-left check in front of the walk. It is correct: all eleven cases pass for all four methods.

### 2026-11-30: any other further optimisation for this example?

Asked after the left-edge version was in. Not in big-O terms: every number has to be read at least once, so O(n) time is the floor, and the left-edge version is there (expected, because it rests on hashing). What is left is smaller:

- loop over the set, not the array, so repeated values cannot bring back the quadratic case (already a loose end);
- stop early: once the best chain is longer than half the distinct values, no other chain can beat it;
- the `size < 2` guard can go if the best starts at 0, because the loop already handles empty and single-value input;
- constant factors: a `HashSet<Integer>` boxes every value and chases pointers, so for mid-sized input a sort of a primitive `int[]` may be faster in practice in spite of O(n log n). This is a claim to measure with JMH, not a result;
- a different problem, not a faster one: if the numbers arrive one at a time and the answer is wanted after each, keep a map from each chain's two ends to its length and join chains as numbers land (or use union-find).

Follow-up, same day: "add these optimisations to the readme with visualisations". Claude added "What is left to gain" to the page: the early stop (a number line with the count of values left), dropping the guard, what the hash set costs in memory beside a sorted `int[]`, and the one-at-a-time version with its map of chain ends. Looping over the set was already pictured under "Repeated values". The page does not claim the sort is faster, only that it has not been ruled out, because nothing has been measured.

## Loose ends

- "What is left to gain" on the page describes changes that are not in the class, so no test backs them: the early stop, dropping the guard, and the one-at-a-time version. Michael to write the ones he wants.

- The claim that sorting an `int[]` can beat the hash set in practice is not measured. A JMH run would settle it.

- The page's problem, signal and solution sections are Claude's draft of 2026-11-30, in new wording with a new example. Michael to read it and put it in his own words.
- The lookup counts in the page's cost table (about 500,000 against about 2,000 for the values 1 to 1,000) are worked out by hand, not measured. A test that counts lookups would back them.
- Michael's three versions were brought in on 2026-11-30 as he pasted them. Spotless reformatted them and nothing else changed. Two names are Claude's and may not match the course's editor: the public method `longest_chain_of_consecutive_numbers` and the third version's name, `chainStartsOnly`, which he pasted as a method body without a name. `sorting` and `bruteForce` were made public so the tests can call them.
- `chainStartsOnly` loops over the array, so many copies of a chain's first value repeat the same walk. Looping over the set is Michael's change to make.
- "What went wrong first" is Claude's account of the session, for Michael to correct.
- Whether the course's site accepted the third version is not recorded.

<!-- Things still not understood, claims not yet verified, ideas for the article. -->
