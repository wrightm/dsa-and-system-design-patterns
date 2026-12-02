# Weekday plan

Drafted by Claude on 2026-11-28 from Michael's answers. A draft until he confirms it. The overview is in [roadmap.md](roadmap.md).

Monday to Friday, two hours a day, aimed at interview loops. Two ordered lists and no dates. A missed day is just a missed day: nothing is rescheduled. Saturday and Sunday have their own plan, [weekend-plan.md](weekend-plan.md).

- **Practice list (`W`), one hour a day.** One coding problem every day, at least. First the 101 course problems in order, then the same problems again, cold.
- **Learning and blog list (`L`), one hour a day.** Data structures and algorithms first, then object-oriented design, then system design: each built in this repo from the version that fails, and written up for the site. Michael writes the code and Claude walks him through it. Claude drafts each article from the topic's `NOTES.md` outside the hour.
- **The two lists keep in step in stage A.** A data structure topic is not started before practice has finished the chapter it belongs to. If learning catches up, the hour goes on the article in hand or on a second problem.
- **Marking an item done:** tick it and add the date, like `- [x] W001 Problem: Pair Sum - Sorted (Easy) (done 2026-11-30)`. `python3 scripts/progress.py` reads those dates and reports the pace and where it leads.
- Every question asked during a sitting goes into the topic's `NOTES.md` the same day.

Problem and chapter titles were read from the course pages on 2026-11-28. The second pass, and the components, tiers and open-source systems suggested for the design stages, are Claude's additions, not the courses'.

## Where this meets the weekend plan

The weekend plan is search and nothing else: Lucene, OpenSearch and plugins. Weekdays build the general data structures; at the weekend the same structures turn up inside a production search engine. When that happens, link the two.

| Built here on weekdays | Where it turns up at the weekend |
|---|---|
| Binary heap, quickselect (learning A8, A17) | Top-k collection of search results; the candidate queues in HNSW |
| Binary search and its invariants (A6) | Skipping through sorted posting lists |
| Bit set (A18) | Live documents and filters in a Lucene segment; filtered vector search |
| Trie (A12) | Lucene's term dictionary and suggesters, which use a finite-state transducer |
| Graph traversal (A13) | HNSW is a search over a layered graph |
| Merge sort (A17) | Merging segments |
| Skip list (C: gaming leaderboard) | Skip data in posting lists |
| Inverted index (C: email service) | The weekend crash course reads Lucene's; the weekday item writes the interview-level summary |
| Consistent hashing, quorums (C) | Compare with how OpenSearch routes documents to shards and replicates them |
| Append-only log (C: message queue) | The translog, and pull-based ingestion |
| Search autocomplete mini project (C) | Lucene's suggesters are its real-system sitting |

When a weekday item reaches something the weekend has already studied, the weekday hour links to those notes and spends its time on the interview framing.

## Practice, first pass: coding patterns

One new problem a day, each solved in `challenges/` with a line on why the pattern fits.

### A1. Two Pointers

- [x] W001 Problem: Pair Sum - Sorted (Easy) (done 2026-11-18)
- [x] W002 Problem: Triplet Sum (Medium) (done 2026-11-19)
- [x] W003 Problem: Is Palindrome Valid (Easy) (done 2026-11-20)
- [x] W004 Problem: Largest Container (Medium) (done 2026-11-21)
- [x] W005 Problem: Shift Zeros to the End (Easy) (done 2026-11-22)
- [x] W006 Problem: Next Lexicographical Sequence (Medium) (done 2026-11-23)

### A2. Hash Maps And Sets

- [x] W007 Problem: Pair Sum - Unsorted (Easy) (done 2026-11-24)
- [x] W008 Problem: Verify Sudoku Board (Medium) (done 2026-11-27)
- [x] W009 Problem: Zero Striping (Medium) (done 2026-11-28)
- [x] W010 Problem: Longest Chain of Consecutive Numbers (Medium) (done 2026-11-30)
- [x] W011 Problem: Geometric Sequence Triplets (Medium) (done 2026-12-01)

### A3. Linked Lists

- [ ] W012 Problem: Linked List Reversal (Easy)
- [ ] W013 Problem: Remove the Kth Last Node From a Linked List (Medium)
- [ ] W014 Problem: Linked List Intersection (Easy)
- [ ] W015 Problem: LRU Cache (Hard)
- [ ] W016 Problem: Palindromic Linked List (Easy)
- [ ] W017 Problem: Flatten a Multi-Level Linked List (Medium)

### A4. Fast And Slow Pointers

- [ ] W018 Problem: Linked List Loop (Easy)
- [ ] W019 Problem: Linked List Midpoint (Easy)
- [ ] W020 Problem: Happy Number (Medium)

### A5. Sliding Window

- [ ] W021 Problem: Substring Anagrams (Medium)
- [ ] W022 Problem: Longest Substring With Unique Characters (Medium)
- [ ] W023 Problem: Longest Uniform Substring After Replacements (Hard)

### A6. Binary Search

- [ ] W024 Problem: Find the Insertion Index (Easy)
- [ ] W025 Problem: First and Last Occurrences of a Number (Medium)
- [ ] W026 Problem: Cutting Wood (Medium)
- [ ] W027 Problem: Find the Target in a Rotated Sorted Array (Medium)
- [ ] W028 Problem: Find the Median From Two Sorted Arrays (Hard)
- [ ] W029 Problem: Matrix Search (Medium)
- [ ] W030 Problem: Local Maxima in Array (Medium)
- [ ] W031 Problem: Weighted Random Selection (Medium)

### A7. Stacks

- [ ] W032 Problem: Valid Parenthesis Expression (Easy)
- [ ] W033 Problem: Next Largest Number to the Right (Medium)
- [ ] W034 Problem: Evaluate Expression (Hard)
- [ ] W035 Problem: Repeated Removal of Adjacent Duplicates (Easy)
- [ ] W036 Problem: Implement a Queue using Stacks (Medium)
- [ ] W037 Problem: Maximums of Sliding Window (Hard)

### A8. Heaps

- [ ] W038 Problem: K Most Frequent Strings (Medium)
- [ ] W039 Problem: Combine Sorted Linked Lists (Medium)
- [ ] W040 Problem: Median of an Integer Stream (Hard)
- [ ] W041 Problem: Sort a K-Sorted Array (Medium)

### A9. Intervals

- [ ] W042 Problem: Merge Overlapping Intervals (Medium)
- [ ] W043 Problem: Identify All Interval Overlaps (Medium)
- [ ] W044 Problem: Largest Overlap of Intervals (Medium)

### A10. Prefix Sums

- [ ] W045 Problem: Sum Between Range (Easy)
- [ ] W046 Problem: K-Sum Subarrays (Medium)
- [ ] W047 Problem: Product Array Without Current Element (Medium)

### A11. Trees

- [ ] W048 Problem: Invert Binary Tree (Easy)
- [ ] W049 Problem: Balanced Binary Tree Validation (Easy)
- [ ] W050 Problem: Rightmost Nodes of a Binary Tree (Medium)
- [ ] W051 Problem: Widest Binary Tree Level (Medium)
- [ ] W052 Problem: Binary Search Tree Validation (Medium)
- [ ] W053 Problem: Lowest Common Ancestor (Medium)
- [ ] W054 Problem: Build Binary Tree From Preorder and Inorder Traversals (Medium)
- [ ] W055 Problem: Maximum Sum of a Continuous Path in a Binary Tree (Hard)
- [ ] W056 Problem: Binary Tree Symmetry (Medium)
- [ ] W057 Problem: Binary Tree Columns (Medium)
- [ ] W058 Problem: Kth Smallest Number in a Binary Search Tree (Medium)
- [ ] W059 Problem: Serialize and Deserialize a Binary Tree (Medium)

### A12. Tries

- [ ] W060 Problem: Design a Trie (Medium)
- [ ] W061 Problem: Insert and Search Words with Wildcards (Medium)
- [ ] W062 Problem: Find All Words on a Board (Hard)

### A13. Graphs

- [ ] W063 Problem: Graph Deep Copy (Medium)
- [ ] W064 Problem: Count Islands (Medium)
- [ ] W065 Problem: Matrix Infection (Medium)
- [ ] W066 Problem: Bipartite Graph Validation (Medium)
- [ ] W067 Problem: Longest Increasing Path (Medium)
- [ ] W068 Problem: Shortest Transformation Sequence (Hard)
- [ ] W069 Problem: Merging Communities (Hard)
- [ ] W070 Problem: Prerequisites (Medium)
- [ ] W071 Problem: Shortest Path (Hard)
- [ ] W072 Problem: Connect the Dots (Medium)

### A14. Backtracking

- [ ] W073 Problem: Find All Permutations (Medium)
- [ ] W074 Problem: Find All Subsets (Medium)
- [ ] W075 Problem: N Queens (Hard)
- [ ] W076 Problem: Combinations of a Sum (Medium)
- [ ] W077 Problem: Phone Keypad Combinations (Medium)

### A15. Dynamic Programming

- [ ] W078 Problem: Climbing Stairs (Easy)
- [ ] W079 Problem: Minimum Coin Combination (Medium)
- [ ] W080 Problem: Matrix Pathways (Medium)
- [ ] W081 Problem: Neighborhood Burglary (Medium)
- [ ] W082 Problem: Longest Common Subsequence (Hard)
- [ ] W083 Problem: Longest Palindrome in a String (Medium)
- [ ] W084 Problem: Maximum Subarray Sum (Medium)
- [ ] W085 Problem: 0/1 Knapsack (Hard)
- [ ] W086 Problem: Largest Square in a Matrix (Medium)

### A16. Greedy

- [ ] W087 Problem: Jump to the End (Medium)
- [ ] W088 Problem: Gas Stations (Hard)
- [ ] W089 Problem: Candies (Medium)

### A17. Sort And Search

- [ ] W090 Problem: Sort Linked List (Medium)
- [ ] W091 Problem: Sort Array (Medium)
- [ ] W092 Problem: Kth Largest Integer (Medium)
- [ ] W093 Problem: Dutch National Flag (Medium)

### A18. Bit Manipulation

- [ ] W094 Problem: Hamming Weights of Integers (Easy)
- [ ] W095 Problem: Lonely Integer (Easy)
- [ ] W096 Problem: Swap Odd and Even Bits (Medium)

### A19. Math And Geometry

- [ ] W097 Problem: Spiral Traversal (Medium)
- [ ] W098 Problem: Reverse 32-Bit Integer (Medium)
- [ ] W099 Problem: Maximum Collinear Points (Hard)
- [ ] W100 Problem: The Josephus Problem (Medium)
- [ ] W101 Problem: Triangle Numbers (Medium)

## Practice, second pass: the same problems, cold

Each problem again without looking at the first solution, against a 30-minute timer, with a note on what slowed you down. When this pass is finished, start it again, hardest first.

- [ ] W102 Redo: Pair Sum - Sorted (Easy)
- [ ] W103 Redo: Triplet Sum (Medium)
- [ ] W104 Redo: Is Palindrome Valid (Easy)
- [ ] W105 Redo: Largest Container (Medium)
- [ ] W106 Redo: Shift Zeros to the End (Easy)
- [ ] W107 Redo: Next Lexicographical Sequence (Medium)
- [ ] W108 Redo: Pair Sum - Unsorted (Easy)
- [ ] W109 Redo: Verify Sudoku Board (Medium)
- [ ] W110 Redo: Zero Striping (Medium)
- [ ] W111 Redo: Longest Chain of Consecutive Numbers (Medium)
- [ ] W112 Redo: Geometric Sequence Triplets (Medium)
- [ ] W113 Redo: Linked List Reversal (Easy)
- [ ] W114 Redo: Remove the Kth Last Node From a Linked List (Medium)
- [ ] W115 Redo: Linked List Intersection (Easy)
- [ ] W116 Redo: LRU Cache (Hard)
- [ ] W117 Redo: Palindromic Linked List (Easy)
- [ ] W118 Redo: Flatten a Multi-Level Linked List (Medium)
- [ ] W119 Redo: Linked List Loop (Easy)
- [ ] W120 Redo: Linked List Midpoint (Easy)
- [ ] W121 Redo: Happy Number (Medium)
- [ ] W122 Redo: Substring Anagrams (Medium)
- [ ] W123 Redo: Longest Substring With Unique Characters (Medium)
- [ ] W124 Redo: Longest Uniform Substring After Replacements (Hard)
- [ ] W125 Redo: Find the Insertion Index (Easy)
- [ ] W126 Redo: First and Last Occurrences of a Number (Medium)
- [ ] W127 Redo: Cutting Wood (Medium)
- [ ] W128 Redo: Find the Target in a Rotated Sorted Array (Medium)
- [ ] W129 Redo: Find the Median From Two Sorted Arrays (Hard)
- [ ] W130 Redo: Matrix Search (Medium)
- [ ] W131 Redo: Local Maxima in Array (Medium)
- [ ] W132 Redo: Weighted Random Selection (Medium)
- [ ] W133 Redo: Valid Parenthesis Expression (Easy)
- [ ] W134 Redo: Next Largest Number to the Right (Medium)
- [ ] W135 Redo: Evaluate Expression (Hard)
- [ ] W136 Redo: Repeated Removal of Adjacent Duplicates (Easy)
- [ ] W137 Redo: Implement a Queue using Stacks (Medium)
- [ ] W138 Redo: Maximums of Sliding Window (Hard)
- [ ] W139 Redo: K Most Frequent Strings (Medium)
- [ ] W140 Redo: Combine Sorted Linked Lists (Medium)
- [ ] W141 Redo: Median of an Integer Stream (Hard)
- [ ] W142 Redo: Sort a K-Sorted Array (Medium)
- [ ] W143 Redo: Merge Overlapping Intervals (Medium)
- [ ] W144 Redo: Identify All Interval Overlaps (Medium)
- [ ] W145 Redo: Largest Overlap of Intervals (Medium)
- [ ] W146 Redo: Sum Between Range (Easy)
- [ ] W147 Redo: K-Sum Subarrays (Medium)
- [ ] W148 Redo: Product Array Without Current Element (Medium)
- [ ] W149 Redo: Invert Binary Tree (Easy)
- [ ] W150 Redo: Balanced Binary Tree Validation (Easy)
- [ ] W151 Redo: Rightmost Nodes of a Binary Tree (Medium)
- [ ] W152 Redo: Widest Binary Tree Level (Medium)
- [ ] W153 Redo: Binary Search Tree Validation (Medium)
- [ ] W154 Redo: Lowest Common Ancestor (Medium)
- [ ] W155 Redo: Build Binary Tree From Preorder and Inorder Traversals (Medium)
- [ ] W156 Redo: Maximum Sum of a Continuous Path in a Binary Tree (Hard)
- [ ] W157 Redo: Binary Tree Symmetry (Medium)
- [ ] W158 Redo: Binary Tree Columns (Medium)
- [ ] W159 Redo: Kth Smallest Number in a Binary Search Tree (Medium)
- [ ] W160 Redo: Serialize and Deserialize a Binary Tree (Medium)
- [ ] W161 Redo: Design a Trie (Medium)
- [ ] W162 Redo: Insert and Search Words with Wildcards (Medium)
- [ ] W163 Redo: Find All Words on a Board (Hard)
- [ ] W164 Redo: Graph Deep Copy (Medium)
- [ ] W165 Redo: Count Islands (Medium)
- [ ] W166 Redo: Matrix Infection (Medium)
- [ ] W167 Redo: Bipartite Graph Validation (Medium)
- [ ] W168 Redo: Longest Increasing Path (Medium)
- [ ] W169 Redo: Shortest Transformation Sequence (Hard)
- [ ] W170 Redo: Merging Communities (Hard)
- [ ] W171 Redo: Prerequisites (Medium)
- [ ] W172 Redo: Shortest Path (Hard)
- [ ] W173 Redo: Connect the Dots (Medium)
- [ ] W174 Redo: Find All Permutations (Medium)
- [ ] W175 Redo: Find All Subsets (Medium)
- [ ] W176 Redo: N Queens (Hard)
- [ ] W177 Redo: Combinations of a Sum (Medium)
- [ ] W178 Redo: Phone Keypad Combinations (Medium)
- [ ] W179 Redo: Climbing Stairs (Easy)
- [ ] W180 Redo: Minimum Coin Combination (Medium)
- [ ] W181 Redo: Matrix Pathways (Medium)
- [ ] W182 Redo: Neighborhood Burglary (Medium)
- [ ] W183 Redo: Longest Common Subsequence (Hard)
- [ ] W184 Redo: Longest Palindrome in a String (Medium)
- [ ] W185 Redo: Maximum Subarray Sum (Medium)
- [ ] W186 Redo: 0/1 Knapsack (Hard)
- [ ] W187 Redo: Largest Square in a Matrix (Medium)
- [ ] W188 Redo: Jump to the End (Medium)
- [ ] W189 Redo: Gas Stations (Hard)
- [ ] W190 Redo: Candies (Medium)
- [ ] W191 Redo: Sort Linked List (Medium)
- [ ] W192 Redo: Sort Array (Medium)
- [ ] W193 Redo: Kth Largest Integer (Medium)
- [ ] W194 Redo: Dutch National Flag (Medium)
- [ ] W195 Redo: Hamming Weights of Integers (Easy)
- [ ] W196 Redo: Lonely Integer (Easy)
- [ ] W197 Redo: Swap Odd and Even Bits (Medium)
- [ ] W198 Redo: Spiral Traversal (Medium)
- [ ] W199 Redo: Reverse 32-Bit Integer (Medium)
- [ ] W200 Redo: Maximum Collinear Points (Hard)
- [ ] W201 Redo: The Josephus Problem (Medium)
- [ ] W202 Redo: Triangle Numbers (Medium)

## Learning and blog, stage A: data structures and algorithms

Each topic follows the practice chapter of the same number.

### A1. After Two Pointers

- [ ] L001 Topic: Dynamic array (1 of 3). Scaffold with `scripts/new-topic.sh`. Write the version that fails: an array that grows by one slot per append, with a test counting the copies.
- [ ] L002 Topic: Dynamic array (2 of 3). Doubling growth, insert and remove with shifting, bounds checks. Unit and property tests against `ArrayList`.
- [ ] L003 Topic: Dynamic array (3 of 3). Record the append-with-resize scenario for the animation. Read `ArrayList.grow` at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A2. After Hash Maps And Sets

- [ ] L004 Topic: Open-addressing hash set (1 of 3). Reread the published hash map article first. Write the version that fails: linear probing where remove just empties the slot, with a test that loses a key.
- [ ] L005 Topic: Open-addressing hash set (2 of 3). Tombstones, load factor, resize. Property tests against `HashSet`.
- [ ] L006 Topic: Open-addressing hash set (3 of 3). JMH run against the chained hash map already published. Record a probe-sequence scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A3. After Linked Lists

- [ ] L007 Topic: Linked list (1 of 2). Write the version that fails: a queue on an array that shifts every element on each remove from the front, with a test counting the moves. Then a singly linked list with a tail pointer.
- [ ] L008 Topic: Linked list (2 of 2). Doubly linked list with a sentinel node: insert, remove and iterate, with tests against `LinkedList`. Read `LinkedList.unlink` at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] L009 Topic: LRU cache (1 of 2). Write the version that fails: recency kept in a plain list, so every `get` scans it. Then the hash map plus doubly linked list version, constant time, with tests.
- [ ] L010 Topic: LRU cache (2 of 2). Read `LinkedHashMap` access order at a pinned JDK tag. Record an eviction scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A4. After Fast And Slow Pointers

- [ ] L011 Topic: Cycle detection (1 of 2). Write the version that fails: a visited set that costs memory per node. Then Floyd's tortoise and hare, with tests, and the proof of where the pointers meet written in your own words in `NOTES.md`.
- [ ] L012 Topic: Cycle detection (2 of 2). Find the start of the cycle. Record a scenario of the two pointers. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A5. After Sliding Window

- [ ] L013 Topic: Ring buffer and deque (1 of 2). Write the version that fails: a window kept in a list that is copied on every slide. Then a fixed ring buffer with head and tail indices, with tests.
- [ ] L014 Topic: Ring buffer and deque (2 of 2). Growable ring-buffer deque. Property tests against `ArrayDeque`; read `ArrayDeque` at a pinned JDK tag. Record a wrap-around scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A6. After Binary Search

- [ ] L015 Topic: Binary search and its invariants (1 of 3). Write the versions that fail: the midpoint that overflows and the loop that never ends, each pinned by a test.
- [ ] L016 Topic: Binary search and its invariants (2 of 3). Lower bound, upper bound and search-on-the-answer, each with its invariant written down. Property tests against a linear scan.
- [ ] L017 Topic: Binary search and its invariants (3 of 3). Read `Arrays.binarySearch` at a pinned JDK tag. Record a scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A7. After Stacks

- [ ] L018 Topic: Stack, queue and the monotonic stack (1 of 3). Array-backed stack and a queue from two stacks, with the amortised cost shown by a test that counts moves.
- [ ] L019 Topic: Stack, queue and the monotonic stack (2 of 3). Write the version that fails: next-greater-element with two nested loops. Then the monotonic stack, and the monotonic deque for window maximums. Property tests against the nested loops.
- [ ] L020 Topic: Stack, queue and the monotonic stack (3 of 3). Record a scenario of the stack popping. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A8. After Heaps

- [ ] L021 Topic: Binary heap (1 of 3). Write the version that fails: top-k by sorting everything. JMH run to record the cost.
- [ ] L022 Topic: Binary heap (2 of 3). Array heap: sift up, sift down, heapify, and a bounded heap for top-k. Property tests against sorting.
- [ ] L023 Topic: Binary heap (3 of 3). Read `PriorityQueue.siftDown` at a pinned JDK tag. Record a sift-down scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A9. After Intervals

- [ ] L024 Topic: Sweep line (1 of 2). Write the version that fails: comparing every pair of intervals. Then sort by start and sweep, with tests.
- [ ] L025 Topic: Sweep line (2 of 2). Maximum overlap by sweeping start and end events. Property tests against the pairwise version. Record a sweep scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A10. After Prefix Sums

- [ ] L026 Topic: Prefix sums and the Fenwick tree (1 of 2). Prefix-sum array and difference array, with tests. Then the version that fails: a prefix array rebuilt on every update.
- [ ] L027 Topic: Prefix sums and the Fenwick tree (2 of 2). Fenwick tree: point update and range query. Property tests against the naive array. Record an update scenario showing which cells change. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A11. After Trees

- [ ] L028 Topic: Binary tree traversal (1 of 2). Write the version that fails: recursive traversal on a tree shaped like a long path, which overflows the stack. Then iterative preorder, inorder and postorder with an explicit stack.
- [ ] L029 Topic: Binary tree traversal (2 of 2). Level-order traversal with a queue. Tests that all four orders match the recursive ones on small trees. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] L030 Topic: Binary search tree and balancing (1 of 3). Write the version that fails: a plain binary search tree fed sorted input, with a test showing its height equals its size.
- [ ] L031 Topic: Binary search tree and balancing (2 of 3). AVL insert with rotations. Property test on the height invariant and against `TreeMap`.
- [ ] L032 Topic: Binary search tree and balancing (3 of 3). Record a rotation scenario. Read how `TreeMap` rebalances (red-black) at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A12. After Tries

- [ ] L033 Topic: Trie (1 of 3). Write the version that fails: prefix search over a hash set, which has to scan every key.
- [ ] L034 Topic: Trie (2 of 3). Trie: insert, search and prefix iteration, with tests.
- [ ] L035 Topic: Trie (3 of 3). Measure memory for array children against map children. Record an insert scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A13. After Graphs

- [ ] L036 Topic: Graph representations and traversal (1 of 3). Write the versions that fail: an adjacency matrix on a sparse graph (memory), and recursive depth-first search on a long path (stack overflow).
- [ ] L037 Topic: Graph representations and traversal (2 of 3). Adjacency list, iterative breadth-first and depth-first search. Tests.
- [ ] L038 Topic: Graph representations and traversal (3 of 3). Record a breadth-first scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] L039 Topic: Topological sort (1 of 2). Write the version that fails: ordering tasks by repeatedly scanning for one with no unmet prerequisite. Then Kahn's algorithm, with cycle detection and tests.
- [ ] L040 Topic: Topological sort (2 of 2). The depth-first version. Property test that both give a valid order. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] L041 Topic: Union-find (1 of 2). Write the version that fails: relabelling every member on each merge. Then union by size with path compression, with a test counting steps.
- [ ] L042 Topic: Union-find (2 of 2). Kruskal's minimum spanning tree on top of it. Record a merge scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] L043 Topic: Shortest paths (1 of 2). Write the version that fails: breadth-first search on a weighted graph, with a test where it returns the wrong path. Then Dijkstra with the heap from the heaps topic.
- [ ] L044 Topic: Shortest paths (2 of 2). Tests against a brute-force search on small graphs, and a test showing why negative edges break it. Record a scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A14. After Backtracking

- [ ] L045 Topic: Backtracking (1 of 2). Write the version that fails: generating every candidate and filtering afterwards, with a test counting candidates. Then choose, explore, undo with pruning.
- [ ] L046 Topic: Backtracking (2 of 2). Record a scenario of the search tree for N queens on a small board. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A15. After Dynamic Programming

- [ ] L047 Topic: Dynamic programming, through edit distance (1 of 3). Write the version that fails: plain recursion, with a test counting the calls.
- [ ] L048 Topic: Dynamic programming, through edit distance (2 of 3). Memoised, tabulated and two-row versions. Property test that all three agree.
- [ ] L049 Topic: Dynamic programming, through edit distance (3 of 3). Record the table filling in. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A16. After Greedy

- [ ] L050 Topic: Greedy algorithms and the exchange argument (1 of 2). Interval scheduling: write the greedy choice that fails (shortest first), pinned by a counter-example test. Then earliest finish time.
- [ ] L051 Topic: Greedy algorithms and the exchange argument (2 of 2). Write the exchange argument for why it is optimal in `NOTES.md`. Property test against brute force on small inputs. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A17. After Sort And Search

- [ ] L052 Topic: Merge sort and quicksort (1 of 3). Write the version that fails: quicksort with the first element as pivot on sorted input, with a test counting comparisons.
- [ ] L053 Topic: Merge sort and quicksort (2 of 3). Merge sort, and quicksort with a random pivot and three-way partition. Property tests against `Arrays.sort`.
- [ ] L054 Topic: Merge sort and quicksort (3 of 3). Put what you did not verify about TimSort and dual-pivot quicksort under Loose ends. Record a partition scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] L055 Topic: Quickselect (1 of 2). Write the version that fails: sorting everything to find one element. Then quickselect, with a property test against sorting.
- [ ] L056 Topic: Quickselect (2 of 2). JMH run against the heap-based top-k. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A18. After Bit Manipulation

- [ ] L057 Topic: Bit set (1 of 2). Write the version that fails: a `boolean[]`, with its memory per flag measured. Then a bit set on `long` words: set, clear, test, count.
- [ ] L058 Topic: Bit set (2 of 2). Union and intersection a word at a time. Property tests against `BitSet`; read `BitSet.wordIndex` at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A19. After Math And Geometry

- [ ] L059 Topic: Integer overflow and exact arithmetic (1 of 2). Write the versions that fail: a reverse that overflows silently and a slope compared as a `double`. Pin each with a test.
- [ ] L060 Topic: Integer overflow and exact arithmetic (2 of 2). Fix them with `Math.addExact`-style checks and slopes as reduced fractions (greatest common divisor). Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

## Learning and blog, stage B: object-oriented design

Starts when stage A is finished. Each design is attempted before its chapter is read, as it would be in an interview.

### B1. Foundations

- [ ] L061 Read chapters 1 and 2: what the interview is, and the framework.
- [ ] L062 Read chapter 3, OOP Fundamentals. Topic: write a `switch` on type that silently misses a newly added type, pinned by a test; then a sealed hierarchy so the compiler catches it.

### B2. Design a Parking Lot

- [ ] L063 Design a Parking Lot: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] L064 Design a Parking Lot: implement your design in `oo-design/` with tests.
- [ ] L065 Design a Parking Lot: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] L066 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L067 Topic (2 of 2). Apply the pattern, with tests.
- [ ] L068 The real thing: find the same modelling problem in a library you use (the JDK first) at a pinned tag, and note what it does differently and why. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B3. Design a Movie Ticket Booking System

- [ ] L069 Design a Movie Ticket Booking System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] L070 Design a Movie Ticket Booking System: implement your design in `oo-design/` with tests.
- [ ] L071 Design a Movie Ticket Booking System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] L072 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L073 Topic (2 of 2). Apply the pattern, with tests.
- [ ] L074 The real thing: find the same modelling problem in a library you use (the JDK first) at a pinned tag, and note what it does differently and why. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B4. Design a Unix File Search System

- [ ] L075 Design a Unix File Search System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] L076 Design a Unix File Search System: implement your design in `oo-design/` with tests.
- [ ] L077 Design a Unix File Search System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] L078 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L079 Topic (2 of 2). Apply the pattern, with tests.
- [ ] L080 The real thing: find the same modelling problem in a library you use (the JDK first) at a pinned tag, and note what it does differently and why. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B5. Design a Vending Machine

- [ ] L081 Design a Vending Machine: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] L082 Design a Vending Machine: implement your design in `oo-design/` with tests.
- [ ] L083 Design a Vending Machine: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] L084 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L085 Topic (2 of 2). Apply the pattern, with tests.
- [ ] L086 The real thing: find the same modelling problem in a library you use (the JDK first) at a pinned tag, and note what it does differently and why. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B6. Design an Elevator System

- [ ] L087 Design an Elevator System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] L088 Design an Elevator System: implement your design in `oo-design/` with tests.
- [ ] L089 Design an Elevator System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] L090 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L091 Topic (2 of 2). Apply the pattern, with tests.
- [ ] L092 The real thing: find the same modelling problem in a library you use (the JDK first) at a pinned tag, and note what it does differently and why. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B7. Design a Grocery Store System

- [ ] L093 Design a Grocery Store System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] L094 Design a Grocery Store System: implement your design in `oo-design/` with tests.
- [ ] L095 Design a Grocery Store System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] L096 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L097 Topic (2 of 2). Apply the pattern, with tests.
- [ ] L098 The real thing: find the same modelling problem in a library you use (the JDK first) at a pinned tag, and note what it does differently and why. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B8. Design a Tic Tac Toe Game

- [ ] L099 Design a Tic Tac Toe Game: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] L100 Design a Tic Tac Toe Game: implement your design in `oo-design/` with tests.
- [ ] L101 Design a Tic Tac Toe Game: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] L102 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L103 Topic (2 of 2). Apply the pattern, with tests.
- [ ] L104 The real thing: find the same modelling problem in a library you use (the JDK first) at a pinned tag, and note what it does differently and why. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B9. Design a Blackjack Game

- [ ] L105 Design a Blackjack Game: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] L106 Design a Blackjack Game: implement your design in `oo-design/` with tests.
- [ ] L107 Design a Blackjack Game: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] L108 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L109 Topic (2 of 2). Apply the pattern, with tests.
- [ ] L110 The real thing: find the same modelling problem in a library you use (the JDK first) at a pinned tag, and note what it does differently and why. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B10. Design a Shipping Locker System

- [ ] L111 Design a Shipping Locker System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] L112 Design a Shipping Locker System: implement your design in `oo-design/` with tests.
- [ ] L113 Design a Shipping Locker System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] L114 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L115 Topic (2 of 2). Apply the pattern, with tests.
- [ ] L116 The real thing: find the same modelling problem in a library you use (the JDK first) at a pinned tag, and note what it does differently and why. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B11. Design an ATM System

- [ ] L117 Design an ATM System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] L118 Design an ATM System: implement your design in `oo-design/` with tests.
- [ ] L119 Design an ATM System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] L120 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L121 Topic (2 of 2). Apply the pattern, with tests.
- [ ] L122 The real thing: find the same modelling problem in a library you use (the JDK first) at a pinned tag, and note what it does differently and why. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B12. Design a Restaurant Management System

- [ ] L123 Design a Restaurant Management System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] L124 Design a Restaurant Management System: implement your design in `oo-design/` with tests.
- [ ] L125 Design a Restaurant Management System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] L126 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L127 Topic (2 of 2). Apply the pattern, with tests.
- [ ] L128 The real thing: find the same modelling problem in a library you use (the JDK first) at a pinned tag, and note what it does differently and why. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

## Learning and blog, stage C: system design

Starts when stage B is finished. Two tiers. Ten chapters get the full treatment in six sittings: design cold, compare with the chapter, a mini project over two sittings, the same part read in a real open-source system, and a table of the cloud services that would fill each box. The other fifteen get four sittings: design cold, compare, and the key component built from the version that fails.

A mini project is one process, in memory, in `system-design/`. It runs the hard part of the design end to end, imports the structures built in stage A instead of rebuilding them, and its article links back to theirs. A real dependency is used only where it teaches something, in a container, in a nested subproject. No cloud account and no spend.

The component, the open-source system and the tier for each chapter are Claude's suggestions, confirmed or changed when the chapter is read.

### C1. Foundations

- [ ] L129 Read "Scale From Zero To Millions Of Users" and write a one-page summary from memory afterwards.
- [ ] L130 Read "Back-of-the-envelope Estimation" and write a one-page summary from memory afterwards.
- [ ] L131 Read "A Framework For System Design Interviews" and write a one-page summary from memory afterwards.

### C2. Design A Rate Limiter (full)

- [ ] L132 Design A Rate Limiter: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L133 Design A Rate Limiter: read the chapter, list where it differs from your design and why, and name the one or two hard parts the mini project will build.
- [ ] L134 Mini project (1 of 2): token bucket and sliding-window counters. Write the version that fails, with the test that shows it.
- [ ] L135 Mini project (2 of 2). The real one, running the hard part end to end, with tests. Link every structure reused from stage A.
- [ ] L136 The real thing: read Bucket4j, and a rate limiter built on Redis at a pinned tag. Note what it does that the mini project does not, and which library a team would use.
- [ ] L137 Cloud: a table of the managed services that fill each box of the design, each checked against its documentation. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C3. Design Consistent Hashing (full)

- [ ] L138 Design Consistent Hashing: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L139 Design Consistent Hashing: read the chapter, list where it differs from your design and why, and name the one or two hard parts the mini project will build.
- [ ] L140 Mini project (1 of 2): a hash ring with virtual nodes. Write the version that fails, with the test that shows it.
- [ ] L141 Mini project (2 of 2). The real one, running the hard part end to end, with tests. Link every structure reused from stage A.
- [ ] L142 The real thing: read the token ring in Apache Cassandra at a pinned tag. Note what it does that the mini project does not, and which library a team would use.
- [ ] L143 Cloud: a table of the managed services that fill each box of the design, each checked against its documentation. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C4. Design A Key-value Store (full)

- [ ] L144 Design A Key-value Store: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L145 Design A Key-value Store: read the chapter, list where it differs from your design and why, and name the one or two hard parts the mini project will build.
- [ ] L146 Mini project (1 of 2): quorum reads and writes with vector clocks. Write the version that fails, with the test that shows it.
- [ ] L147 Mini project (2 of 2). The real one, running the hard part end to end, with tests. Link every structure reused from stage A.
- [ ] L148 The real thing: read Apache Cassandra's read and write path at a pinned tag. Note what it does that the mini project does not, and which library a team would use.
- [ ] L149 Cloud: a table of the managed services that fill each box of the design, each checked against its documentation. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C5. Design A Unique ID Generator In Distributed Systems (full)

- [ ] L150 Design A Unique ID Generator In Distributed Systems: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L151 Design A Unique ID Generator In Distributed Systems: read the chapter, list where it differs from your design and why, and name the one or two hard parts the mini project will build.
- [ ] L152 Mini project (1 of 2): a Snowflake-style identifier. Write the version that fails, with the test that shows it.
- [ ] L153 Mini project (2 of 2). The real one, running the hard part end to end, with tests. Link every structure reused from stage A.
- [ ] L154 The real thing: read Twitter's archived Snowflake source, and Sonyflake at a pinned tag. Note what it does that the mini project does not, and which library a team would use.
- [ ] L155 Cloud: a table of the managed services that fill each box of the design, each checked against its documentation. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C6. Design A URL Shortener (full)

- [ ] L156 Design A URL Shortener: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L157 Design A URL Shortener: read the chapter, list where it differs from your design and why, and name the one or two hard parts the mini project will build.
- [ ] L158 Mini project (1 of 2): base-62 encoding and collision handling. Write the version that fails, with the test that shows it.
- [ ] L159 Mini project (2 of 2). The real one, running the hard part end to end, with tests. Link every structure reused from stage A.
- [ ] L160 The real thing: read the Sqids library, and one open-source shortener at a pinned tag. Note what it does that the mini project does not, and which library a team would use.
- [ ] L161 Cloud: a table of the managed services that fill each box of the design, each checked against its documentation. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C7. Design A Web Crawler

- [ ] L162 Design A Web Crawler: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L163 Design A Web Crawler: read the chapter, list where it differs from your design and why.
- [ ] L164 Topic: a bloom filter for seen URLs (1 of 2). Write the version that fails.
- [ ] L165 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C8. Design A Notification System

- [ ] L166 Design A Notification System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L167 Design A Notification System: read the chapter, list where it differs from your design and why.
- [ ] L168 Topic: retry with backoff and de-duplication (1 of 2). Write the version that fails.
- [ ] L169 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C9. Design A News Feed System (full)

- [ ] L170 Design A News Feed System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L171 Design A News Feed System: read the chapter, list where it differs from your design and why, and name the one or two hard parts the mini project will build.
- [ ] L172 Mini project (1 of 2): fan-out on write against fan-out on read. Write the version that fails, with the test that shows it.
- [ ] L173 Mini project (2 of 2). The real one, running the hard part end to end, with tests. Link every structure reused from stage A.
- [ ] L174 The real thing: read Mastodon's feed manager at a pinned tag. Note what it does that the mini project does not, and which library a team would use.
- [ ] L175 Cloud: a table of the managed services that fill each box of the design, each checked against its documentation. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C10. Design A Chat System

- [ ] L176 Design A Chat System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L177 Design A Chat System: read the chapter, list where it differs from your design and why.
- [ ] L178 Topic: message ordering and delivery acknowledgements (1 of 2). Write the version that fails.
- [ ] L179 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C11. Design A Search Autocomplete System (full)

- [ ] L180 Design A Search Autocomplete System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L181 Design A Search Autocomplete System: read the chapter, list where it differs from your design and why, and name the one or two hard parts the mini project will build.
- [ ] L182 Mini project (1 of 2): a trie with top-k cached per node. Write the version that fails, with the test that shows it.
- [ ] L183 Mini project (2 of 2). The real one, running the hard part end to end, with tests. Link every structure reused from stage A.
- [ ] L184 The real thing: read Lucene's suggesters, which the weekend plan also reads at a pinned tag. Note what it does that the mini project does not, and which library a team would use.
- [ ] L185 Cloud: a table of the managed services that fill each box of the design, each checked against its documentation. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C12. Design YouTube

- [ ] L186 Design YouTube: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L187 Design YouTube: read the chapter, list where it differs from your design and why.
- [ ] L188 Topic: chunked upload and resumable transfer (1 of 2). Write the version that fails.
- [ ] L189 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C13. Design Google Drive

- [ ] L190 Design Google Drive: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L191 Design Google Drive: read the chapter, list where it differs from your design and why.
- [ ] L192 Topic: block-level delta sync (1 of 2). Write the version that fails.
- [ ] L193 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C14. Proximity Service

- [ ] L194 Proximity Service: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L195 Proximity Service: read the chapter, list where it differs from your design and why.
- [ ] L196 Topic: geohash and quadtree (1 of 2). Write the version that fails.
- [ ] L197 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C15. Nearby Friends

- [ ] L198 Nearby Friends: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L199 Nearby Friends: read the chapter, list where it differs from your design and why.
- [ ] L200 Topic: publish and subscribe channels (1 of 2). Write the version that fails.
- [ ] L201 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C16. Google Maps

- [ ] L202 Google Maps: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L203 Google Maps: read the chapter, list where it differs from your design and why.
- [ ] L204 Topic: A* over a road graph (1 of 2). Write the version that fails.
- [ ] L205 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C17. Distributed Message Queue (full)

- [ ] L206 Distributed Message Queue: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L207 Distributed Message Queue: read the chapter, list where it differs from your design and why, and name the one or two hard parts the mini project will build.
- [ ] L208 Mini project (1 of 2): an append-only log with offsets. Write the version that fails, with the test that shows it.
- [ ] L209 Mini project (2 of 2). The real one, running the hard part end to end, with tests. Link every structure reused from stage A.
- [ ] L210 The real thing: read the log segments in Apache Kafka at a pinned tag. Note what it does that the mini project does not, and which library a team would use.
- [ ] L211 Cloud: a table of the managed services that fill each box of the design, each checked against its documentation. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C18. Metrics Monitoring and Alerting System

- [ ] L212 Metrics Monitoring and Alerting System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L213 Metrics Monitoring and Alerting System: read the chapter, list where it differs from your design and why.
- [ ] L214 Topic: time-series storage and downsampling (1 of 2). Write the version that fails.
- [ ] L215 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C19. Ad Click Event Aggregation

- [ ] L216 Ad Click Event Aggregation: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L217 Ad Click Event Aggregation: read the chapter, list where it differs from your design and why.
- [ ] L218 Topic: windowed stream aggregation (1 of 2). Write the version that fails.
- [ ] L219 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C20. Hotel Reservation System

- [ ] L220 Hotel Reservation System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L221 Hotel Reservation System: read the chapter, list where it differs from your design and why.
- [ ] L222 Topic: optimistic locking against double booking (1 of 2). Write the version that fails.
- [ ] L223 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C21. Distributed Email Service

- [ ] L224 Distributed Email Service: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L225 Distributed Email Service: read the chapter, list where it differs from your design and why.
- [ ] L226 Topic: an inverted index for mail search (1 of 2). Write the version that fails.
- [ ] L227 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C22. S3-like Object Storage

- [ ] L228 S3-like Object Storage: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L229 S3-like Object Storage: read the chapter, list where it differs from your design and why.
- [ ] L230 Topic: erasure coding against replication (1 of 2). Write the version that fails.
- [ ] L231 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C23. Real-time Gaming Leaderboard (full)

- [ ] L232 Real-time Gaming Leaderboard: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L233 Real-time Gaming Leaderboard: read the chapter, list where it differs from your design and why, and name the one or two hard parts the mini project will build.
- [ ] L234 Mini project (1 of 2): a skip list as a sorted set. Write the version that fails, with the test that shows it.
- [ ] L235 Mini project (2 of 2). The real one, running the hard part end to end, with tests. Link every structure reused from stage A.
- [ ] L236 The real thing: read the sorted set in Redis at a pinned tag. Note what it does that the mini project does not, and which library a team would use.
- [ ] L237 Cloud: a table of the managed services that fill each box of the design, each checked against its documentation. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C24. Payment System (full)

- [ ] L238 Payment System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L239 Payment System: read the chapter, list where it differs from your design and why, and name the one or two hard parts the mini project will build.
- [ ] L240 Mini project (1 of 2): idempotency keys and a double-entry ledger. Write the version that fails, with the test that shows it.
- [ ] L241 Mini project (2 of 2). The real one, running the hard part end to end, with tests. Link every structure reused from stage A.
- [ ] L242 The real thing: read the ledger in TigerBeetle at a pinned tag. Note what it does that the mini project does not, and which library a team would use.
- [ ] L243 Cloud: a table of the managed services that fill each box of the design, each checked against its documentation. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C25. Digital Wallet

- [ ] L244 Digital Wallet: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L245 Digital Wallet: read the chapter, list where it differs from your design and why.
- [ ] L246 Topic: sagas against two-phase commit (1 of 2). Write the version that fails.
- [ ] L247 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C26. Stock Exchange

- [ ] L248 Stock Exchange: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] L249 Stock Exchange: read the chapter, list where it differs from your design and why.
- [ ] L250 Topic: an order book and matching engine (1 of 2). Write the version that fails.
- [ ] L251 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
