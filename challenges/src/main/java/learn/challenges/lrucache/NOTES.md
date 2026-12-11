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

## Loose ends

- The course's starter code (class name, method names, parameter types) was not read. Check it against the page before the class is named.
- Whether the course's page gives constraints is not known here.

<!-- Things still not understood, claims not yet verified, ideas for the article. -->
