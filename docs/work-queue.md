# Work queue

Drafted by Claude on 2026-11-28 from Michael's answers. A draft until he confirms it. The overview is in [roadmap.md](roadmap.md).

Two ordered lists and no dates. A missed day is just a missed day: nothing is rescheduled.

- **Weekday list (`W`):** interview preparation, two hours a day, Monday to Friday, one item an hour. Michael writes the code and Claude walks him through it. Claude drafts each article from the topic's `NOTES.md` outside those hours.
- **The first hour is always a coding problem**, at least one every day. Take the first unticked Problem item, even when that means stepping over Topic items. The second hour takes the first unticked item of any kind. So a chapter's data structure is built just after its problems, while the next chapter's problems have already begun.
- **Weekend list (`P`):** the search platform and open-source work, in its own repository. One item is about half a weekend.
- **Marking an item done:** tick it and add the date, like `- [x] W001 Problem: Pair Sum - Sorted (Easy) (done 2026-11-30)`. `python3 scripts/progress.py` reads those dates and reports the pace and where it leads.
- Every question asked during a sitting goes into the topic's `NOTES.md` the same day.

A **Problem** item is one course exercise, solved in `challenges/` with a line on why the pattern fits. A **Topic** item builds the data structure or algorithm the chapter rests on, starting from the version that fails. A **Redo** item, in stages B and C, solves an earlier problem again without looking at the first solution.

Problem and chapter titles were read from the course pages on 2026-11-28. The Redo items, and the topic suggested for each system design chapter, are Claude's additions, not the courses'.

## Weekdays, stage A: coding patterns with their data structures and algorithms

### A1. Two Pointers

- [ ] W001 Problem: Pair Sum - Sorted (Easy)
- [ ] W002 Problem: Triplet Sum (Medium)
- [ ] W003 Problem: Is Palindrome Valid (Easy)
- [ ] W004 Problem: Largest Container (Medium)
- [ ] W005 Problem: Shift Zeros to the End (Easy)
- [ ] W006 Problem: Next Lexicographical Sequence (Medium)
- [ ] W007 Topic: Dynamic array (1 of 3). Scaffold with `scripts/new-topic.sh`. Write the version that fails: an array that grows by one slot per append, with a test counting the copies.
- [ ] W008 Topic: Dynamic array (2 of 3). Doubling growth, insert and remove with shifting, bounds checks. Unit and property tests against `ArrayList`.
- [ ] W009 Topic: Dynamic array (3 of 3). Record the append-with-resize scenario for the animation. Read `ArrayList.grow` at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A2. Hash Maps And Sets

- [ ] W010 Problem: Pair Sum - Unsorted (Easy)
- [ ] W011 Problem: Verify Sudoku Board (Medium)
- [ ] W012 Problem: Zero Striping (Medium)
- [ ] W013 Problem: Longest Chain of Consecutive Numbers (Medium)
- [ ] W014 Problem: Geometric Sequence Triplets (Medium)
- [ ] W015 Topic: Open-addressing hash set (1 of 3). Reread the published hash map article first. Write the version that fails: linear probing where remove just empties the slot, with a test that loses a key.
- [ ] W016 Topic: Open-addressing hash set (2 of 3). Tombstones, load factor, resize. Property tests against `HashSet`.
- [ ] W017 Topic: Open-addressing hash set (3 of 3). JMH run against the chained hash map already published. Record a probe-sequence scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A3. Linked Lists

- [ ] W018 Problem: Linked List Reversal (Easy)
- [ ] W019 Problem: Remove the Kth Last Node From a Linked List (Medium)
- [ ] W020 Problem: Linked List Intersection (Easy)
- [ ] W021 Problem: LRU Cache (Hard)
- [ ] W022 Problem: Palindromic Linked List (Easy)
- [ ] W023 Problem: Flatten a Multi-Level Linked List (Medium)
- [ ] W024 Topic: Linked list (1 of 2). Write the version that fails: a queue on an array that shifts every element on each remove from the front, with a test counting the moves. Then a singly linked list with a tail pointer.
- [ ] W025 Topic: Linked list (2 of 2). Doubly linked list with a sentinel node: insert, remove and iterate, with tests against `LinkedList`. Read `LinkedList.unlink` at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] W026 Topic: LRU cache (1 of 2). Write the version that fails: recency kept in a plain list, so every `get` scans it. Then the hash map plus doubly linked list version, constant time, with tests.
- [ ] W027 Topic: LRU cache (2 of 2). Read `LinkedHashMap` access order at a pinned JDK tag. Record an eviction scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A4. Fast And Slow Pointers

- [ ] W028 Problem: Linked List Loop (Easy)
- [ ] W029 Problem: Linked List Midpoint (Easy)
- [ ] W030 Problem: Happy Number (Medium)
- [ ] W031 Topic: Cycle detection (1 of 2). Write the version that fails: a visited set that costs memory per node. Then Floyd's tortoise and hare, with tests, and the proof of where the pointers meet written in your own words in `NOTES.md`.
- [ ] W032 Topic: Cycle detection (2 of 2). Find the start of the cycle. Record a scenario of the two pointers. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A5. Sliding Window

- [ ] W033 Problem: Substring Anagrams (Medium)
- [ ] W034 Problem: Longest Substring With Unique Characters (Medium)
- [ ] W035 Problem: Longest Uniform Substring After Replacements (Hard)
- [ ] W036 Topic: Ring buffer and deque (1 of 2). Write the version that fails: a window kept in a list that is copied on every slide. Then a fixed ring buffer with head and tail indices, with tests.
- [ ] W037 Topic: Ring buffer and deque (2 of 2). Growable ring-buffer deque. Property tests against `ArrayDeque`; read `ArrayDeque` at a pinned JDK tag. Record a wrap-around scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A6. Binary Search

- [ ] W038 Problem: Find the Insertion Index (Easy)
- [ ] W039 Problem: First and Last Occurrences of a Number (Medium)
- [ ] W040 Problem: Cutting Wood (Medium)
- [ ] W041 Problem: Find the Target in a Rotated Sorted Array (Medium)
- [ ] W042 Problem: Find the Median From Two Sorted Arrays (Hard)
- [ ] W043 Problem: Matrix Search (Medium)
- [ ] W044 Problem: Local Maxima in Array (Medium)
- [ ] W045 Problem: Weighted Random Selection (Medium)
- [ ] W046 Topic: Binary search and its invariants (1 of 3). Write the versions that fail: the midpoint that overflows and the loop that never ends, each pinned by a test.
- [ ] W047 Topic: Binary search and its invariants (2 of 3). Lower bound, upper bound and search-on-the-answer, each with its invariant written down. Property tests against a linear scan.
- [ ] W048 Topic: Binary search and its invariants (3 of 3). Read `Arrays.binarySearch` at a pinned JDK tag. Record a scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A7. Stacks

- [ ] W049 Problem: Valid Parenthesis Expression (Easy)
- [ ] W050 Problem: Next Largest Number to the Right (Medium)
- [ ] W051 Problem: Evaluate Expression (Hard)
- [ ] W052 Problem: Repeated Removal of Adjacent Duplicates (Easy)
- [ ] W053 Problem: Implement a Queue using Stacks (Medium)
- [ ] W054 Problem: Maximums of Sliding Window (Hard)
- [ ] W055 Topic: Stack, queue and the monotonic stack (1 of 3). Array-backed stack and a queue from two stacks, with the amortised cost shown by a test that counts moves.
- [ ] W056 Topic: Stack, queue and the monotonic stack (2 of 3). Write the version that fails: next-greater-element with two nested loops. Then the monotonic stack, and the monotonic deque for window maximums. Property tests against the nested loops.
- [ ] W057 Topic: Stack, queue and the monotonic stack (3 of 3). Record a scenario of the stack popping. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A8. Heaps

- [ ] W058 Problem: K Most Frequent Strings (Medium)
- [ ] W059 Problem: Combine Sorted Linked Lists (Medium)
- [ ] W060 Problem: Median of an Integer Stream (Hard)
- [ ] W061 Problem: Sort a K-Sorted Array (Medium)
- [ ] W062 Topic: Binary heap (1 of 3). Write the version that fails: top-k by sorting everything. JMH run to record the cost.
- [ ] W063 Topic: Binary heap (2 of 3). Array heap: sift up, sift down, heapify, and a bounded heap for top-k. Property tests against sorting.
- [ ] W064 Topic: Binary heap (3 of 3). Read `PriorityQueue.siftDown` at a pinned JDK tag. Record a sift-down scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A9. Intervals

- [ ] W065 Problem: Merge Overlapping Intervals (Medium)
- [ ] W066 Problem: Identify All Interval Overlaps (Medium)
- [ ] W067 Problem: Largest Overlap of Intervals (Medium)
- [ ] W068 Topic: Sweep line (1 of 2). Write the version that fails: comparing every pair of intervals. Then sort by start and sweep, with tests.
- [ ] W069 Topic: Sweep line (2 of 2). Maximum overlap by sweeping start and end events. Property tests against the pairwise version. Record a sweep scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A10. Prefix Sums

- [ ] W070 Problem: Sum Between Range (Easy)
- [ ] W071 Problem: K-Sum Subarrays (Medium)
- [ ] W072 Problem: Product Array Without Current Element (Medium)
- [ ] W073 Topic: Prefix sums and the Fenwick tree (1 of 2). Prefix-sum array and difference array, with tests. Then the version that fails: a prefix array rebuilt on every update.
- [ ] W074 Topic: Prefix sums and the Fenwick tree (2 of 2). Fenwick tree: point update and range query. Property tests against the naive array. Record an update scenario showing which cells change. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A11. Trees

- [ ] W075 Problem: Invert Binary Tree (Easy)
- [ ] W076 Problem: Balanced Binary Tree Validation (Easy)
- [ ] W077 Problem: Rightmost Nodes of a Binary Tree (Medium)
- [ ] W078 Problem: Widest Binary Tree Level (Medium)
- [ ] W079 Problem: Binary Search Tree Validation (Medium)
- [ ] W080 Problem: Lowest Common Ancestor (Medium)
- [ ] W081 Problem: Build Binary Tree From Preorder and Inorder Traversals (Medium)
- [ ] W082 Problem: Maximum Sum of a Continuous Path in a Binary Tree (Hard)
- [ ] W083 Problem: Binary Tree Symmetry (Medium)
- [ ] W084 Problem: Binary Tree Columns (Medium)
- [ ] W085 Problem: Kth Smallest Number in a Binary Search Tree (Medium)
- [ ] W086 Problem: Serialize and Deserialize a Binary Tree (Medium)
- [ ] W087 Topic: Binary tree traversal (1 of 2). Write the version that fails: recursive traversal on a tree shaped like a long path, which overflows the stack. Then iterative preorder, inorder and postorder with an explicit stack.
- [ ] W088 Topic: Binary tree traversal (2 of 2). Level-order traversal with a queue. Tests that all four orders match the recursive ones on small trees. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] W089 Topic: Binary search tree and balancing (1 of 3). Write the version that fails: a plain binary search tree fed sorted input, with a test showing its height equals its size.
- [ ] W090 Topic: Binary search tree and balancing (2 of 3). AVL insert with rotations. Property test on the height invariant and against `TreeMap`.
- [ ] W091 Topic: Binary search tree and balancing (3 of 3). Record a rotation scenario. Read how `TreeMap` rebalances (red-black) at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A12. Tries

- [ ] W092 Problem: Design a Trie (Medium)
- [ ] W093 Problem: Insert and Search Words with Wildcards (Medium)
- [ ] W094 Problem: Find All Words on a Board (Hard)
- [ ] W095 Topic: Trie (1 of 3). Write the version that fails: prefix search over a hash set, which has to scan every key.
- [ ] W096 Topic: Trie (2 of 3). Trie: insert, search and prefix iteration, with tests.
- [ ] W097 Topic: Trie (3 of 3). Measure memory for array children against map children. Record an insert scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A13. Graphs

- [ ] W098 Problem: Graph Deep Copy (Medium)
- [ ] W099 Problem: Count Islands (Medium)
- [ ] W100 Problem: Matrix Infection (Medium)
- [ ] W101 Problem: Bipartite Graph Validation (Medium)
- [ ] W102 Problem: Longest Increasing Path (Medium)
- [ ] W103 Problem: Shortest Transformation Sequence (Hard)
- [ ] W104 Problem: Merging Communities (Hard)
- [ ] W105 Problem: Prerequisites (Medium)
- [ ] W106 Problem: Shortest Path (Hard)
- [ ] W107 Problem: Connect the Dots (Medium)
- [ ] W108 Topic: Graph representations and traversal (1 of 3). Write the versions that fail: an adjacency matrix on a sparse graph (memory), and recursive depth-first search on a long path (stack overflow).
- [ ] W109 Topic: Graph representations and traversal (2 of 3). Adjacency list, iterative breadth-first and depth-first search. Tests.
- [ ] W110 Topic: Graph representations and traversal (3 of 3). Record a breadth-first scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] W111 Topic: Topological sort (1 of 2). Write the version that fails: ordering tasks by repeatedly scanning for one with no unmet prerequisite. Then Kahn's algorithm, with cycle detection and tests.
- [ ] W112 Topic: Topological sort (2 of 2). The depth-first version. Property test that both give a valid order. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] W113 Topic: Union-find (1 of 2). Write the version that fails: relabelling every member on each merge. Then union by size with path compression, with a test counting steps.
- [ ] W114 Topic: Union-find (2 of 2). Kruskal's minimum spanning tree on top of it. Record a merge scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] W115 Topic: Shortest paths (1 of 2). Write the version that fails: breadth-first search on a weighted graph, with a test where it returns the wrong path. Then Dijkstra with the heap from the heaps topic.
- [ ] W116 Topic: Shortest paths (2 of 2). Tests against a brute-force search on small graphs, and a test showing why negative edges break it. Record a scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A14. Backtracking

- [ ] W117 Problem: Find All Permutations (Medium)
- [ ] W118 Problem: Find All Subsets (Medium)
- [ ] W119 Problem: N Queens (Hard)
- [ ] W120 Problem: Combinations of a Sum (Medium)
- [ ] W121 Problem: Phone Keypad Combinations (Medium)
- [ ] W122 Topic: Backtracking (1 of 2). Write the version that fails: generating every candidate and filtering afterwards, with a test counting candidates. Then choose, explore, undo with pruning.
- [ ] W123 Topic: Backtracking (2 of 2). Record a scenario of the search tree for N queens on a small board. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A15. Dynamic Programming

- [ ] W124 Problem: Climbing Stairs (Easy)
- [ ] W125 Problem: Minimum Coin Combination (Medium)
- [ ] W126 Problem: Matrix Pathways (Medium)
- [ ] W127 Problem: Neighborhood Burglary (Medium)
- [ ] W128 Problem: Longest Common Subsequence (Hard)
- [ ] W129 Problem: Longest Palindrome in a String (Medium)
- [ ] W130 Problem: Maximum Subarray Sum (Medium)
- [ ] W131 Problem: 0/1 Knapsack (Hard)
- [ ] W132 Problem: Largest Square in a Matrix (Medium)
- [ ] W133 Topic: Dynamic programming, through edit distance (1 of 3). Write the version that fails: plain recursion, with a test counting the calls.
- [ ] W134 Topic: Dynamic programming, through edit distance (2 of 3). Memoised, tabulated and two-row versions. Property test that all three agree.
- [ ] W135 Topic: Dynamic programming, through edit distance (3 of 3). Record the table filling in. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A16. Greedy

- [ ] W136 Problem: Jump to the End (Medium)
- [ ] W137 Problem: Gas Stations (Hard)
- [ ] W138 Problem: Candies (Medium)
- [ ] W139 Topic: Greedy algorithms and the exchange argument (1 of 2). Interval scheduling: write the greedy choice that fails (shortest first), pinned by a counter-example test. Then earliest finish time.
- [ ] W140 Topic: Greedy algorithms and the exchange argument (2 of 2). Write the exchange argument for why it is optimal in `NOTES.md`. Property test against brute force on small inputs. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A17. Sort And Search

- [ ] W141 Problem: Sort Linked List (Medium)
- [ ] W142 Problem: Sort Array (Medium)
- [ ] W143 Problem: Kth Largest Integer (Medium)
- [ ] W144 Problem: Dutch National Flag (Medium)
- [ ] W145 Topic: Merge sort and quicksort (1 of 3). Write the version that fails: quicksort with the first element as pivot on sorted input, with a test counting comparisons.
- [ ] W146 Topic: Merge sort and quicksort (2 of 3). Merge sort, and quicksort with a random pivot and three-way partition. Property tests against `Arrays.sort`.
- [ ] W147 Topic: Merge sort and quicksort (3 of 3). Put what you did not verify about TimSort and dual-pivot quicksort under Loose ends. Record a partition scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] W148 Topic: Quickselect (1 of 2). Write the version that fails: sorting everything to find one element. Then quickselect, with a property test against sorting.
- [ ] W149 Topic: Quickselect (2 of 2). JMH run against the heap-based top-k. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A18. Bit Manipulation

- [ ] W150 Problem: Hamming Weights of Integers (Easy)
- [ ] W151 Problem: Lonely Integer (Easy)
- [ ] W152 Problem: Swap Odd and Even Bits (Medium)
- [ ] W153 Topic: Bit set (1 of 2). Write the version that fails: a `boolean[]`, with its memory per flag measured. Then a bit set on `long` words: set, clear, test, count.
- [ ] W154 Topic: Bit set (2 of 2). Union and intersection a word at a time. Property tests against `BitSet`; read `BitSet.wordIndex` at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A19. Math And Geometry

- [ ] W155 Problem: Spiral Traversal (Medium)
- [ ] W156 Problem: Reverse 32-Bit Integer (Medium)
- [ ] W157 Problem: Maximum Collinear Points (Hard)
- [ ] W158 Problem: The Josephus Problem (Medium)
- [ ] W159 Problem: Triangle Numbers (Medium)
- [ ] W160 Topic: Integer overflow and exact arithmetic (1 of 2). Write the versions that fail: a reverse that overflows silently and a slope compared as a `double`. Pin each with a test.
- [ ] W161 Topic: Integer overflow and exact arithmetic (2 of 2). Fix them with `Math.addExact`-style checks and slopes as reduced fractions (greatest common divisor). Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

## Weekdays, stage B: object-oriented design

Starts when stage A is finished. The first hour of each day redoes one coding problem from stage A, in course order; the second hour is the design work. Each design is attempted before its chapter is read, as it would be in an interview.

### B1. Foundations

- [ ] W162 Redo: Pair Sum - Sorted (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W163 Read chapters 1 and 2: what the interview is, and the framework.
- [ ] W164 Redo: Triplet Sum (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W165 Read chapter 3, OOP Fundamentals. Topic: write a `switch` on type that silently misses a newly added type, pinned by a test; then a sealed hierarchy so the compiler catches it.

### B2. Design a Parking Lot

- [ ] W166 Redo: Is Palindrome Valid (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W167 Design a Parking Lot: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W168 Redo: Largest Container (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W169 Design a Parking Lot: implement your design in `oo-design/` with tests.
- [ ] W170 Redo: Shift Zeros to the End (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W171 Design a Parking Lot: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W172 Redo: Next Lexicographical Sequence (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W173 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W174 Redo: Pair Sum - Unsorted (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W175 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B3. Design a Movie Ticket Booking System

- [ ] W176 Redo: Verify Sudoku Board (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W177 Design a Movie Ticket Booking System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W178 Redo: Zero Striping (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W179 Design a Movie Ticket Booking System: implement your design in `oo-design/` with tests.
- [ ] W180 Redo: Longest Chain of Consecutive Numbers (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W181 Design a Movie Ticket Booking System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W182 Redo: Geometric Sequence Triplets (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W183 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W184 Redo: Linked List Reversal (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W185 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B4. Design a Unix File Search System

- [ ] W186 Redo: Remove the Kth Last Node From a Linked List (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W187 Design a Unix File Search System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W188 Redo: Linked List Intersection (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W189 Design a Unix File Search System: implement your design in `oo-design/` with tests.
- [ ] W190 Redo: LRU Cache (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W191 Design a Unix File Search System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W192 Redo: Palindromic Linked List (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W193 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W194 Redo: Flatten a Multi-Level Linked List (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W195 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B5. Design a Vending Machine

- [ ] W196 Redo: Linked List Loop (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W197 Design a Vending Machine: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W198 Redo: Linked List Midpoint (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W199 Design a Vending Machine: implement your design in `oo-design/` with tests.
- [ ] W200 Redo: Happy Number (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W201 Design a Vending Machine: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W202 Redo: Substring Anagrams (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W203 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W204 Redo: Longest Substring With Unique Characters (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W205 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B6. Design an Elevator System

- [ ] W206 Redo: Longest Uniform Substring After Replacements (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W207 Design an Elevator System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W208 Redo: Find the Insertion Index (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W209 Design an Elevator System: implement your design in `oo-design/` with tests.
- [ ] W210 Redo: First and Last Occurrences of a Number (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W211 Design an Elevator System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W212 Redo: Cutting Wood (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W213 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W214 Redo: Find the Target in a Rotated Sorted Array (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W215 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B7. Design a Grocery Store System

- [ ] W216 Redo: Find the Median From Two Sorted Arrays (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W217 Design a Grocery Store System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W218 Redo: Matrix Search (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W219 Design a Grocery Store System: implement your design in `oo-design/` with tests.
- [ ] W220 Redo: Local Maxima in Array (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W221 Design a Grocery Store System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W222 Redo: Weighted Random Selection (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W223 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W224 Redo: Valid Parenthesis Expression (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W225 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B8. Design a Tic Tac Toe Game

- [ ] W226 Redo: Next Largest Number to the Right (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W227 Design a Tic Tac Toe Game: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W228 Redo: Evaluate Expression (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W229 Design a Tic Tac Toe Game: implement your design in `oo-design/` with tests.
- [ ] W230 Redo: Repeated Removal of Adjacent Duplicates (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W231 Design a Tic Tac Toe Game: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W232 Redo: Implement a Queue using Stacks (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W233 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W234 Redo: Maximums of Sliding Window (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W235 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B9. Design a Blackjack Game

- [ ] W236 Redo: K Most Frequent Strings (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W237 Design a Blackjack Game: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W238 Redo: Combine Sorted Linked Lists (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W239 Design a Blackjack Game: implement your design in `oo-design/` with tests.
- [ ] W240 Redo: Median of an Integer Stream (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W241 Design a Blackjack Game: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W242 Redo: Sort a K-Sorted Array (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W243 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W244 Redo: Merge Overlapping Intervals (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W245 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B10. Design a Shipping Locker System

- [ ] W246 Redo: Identify All Interval Overlaps (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W247 Design a Shipping Locker System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W248 Redo: Largest Overlap of Intervals (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W249 Design a Shipping Locker System: implement your design in `oo-design/` with tests.
- [ ] W250 Redo: Sum Between Range (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W251 Design a Shipping Locker System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W252 Redo: K-Sum Subarrays (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W253 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W254 Redo: Product Array Without Current Element (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W255 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B11. Design an ATM System

- [ ] W256 Redo: Invert Binary Tree (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W257 Design an ATM System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W258 Redo: Balanced Binary Tree Validation (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W259 Design an ATM System: implement your design in `oo-design/` with tests.
- [ ] W260 Redo: Rightmost Nodes of a Binary Tree (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W261 Design an ATM System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W262 Redo: Widest Binary Tree Level (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W263 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W264 Redo: Binary Search Tree Validation (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W265 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B12. Design a Restaurant Management System

- [ ] W266 Redo: Lowest Common Ancestor (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W267 Design a Restaurant Management System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W268 Redo: Build Binary Tree From Preorder and Inorder Traversals (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W269 Design a Restaurant Management System: implement your design in `oo-design/` with tests.
- [ ] W270 Redo: Maximum Sum of a Continuous Path in a Binary Tree (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W271 Design a Restaurant Management System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W272 Redo: Binary Tree Symmetry (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W273 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W274 Redo: Binary Tree Columns (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W275 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

## Weekdays, stage C: system design

Starts when stage B is finished. The first hour is still one coding problem redone; when the list of 101 runs out it starts again. The topic named for each chapter is a suggestion to confirm once the chapter has been read.

### C1. Foundations

- [ ] W276 Redo: Kth Smallest Number in a Binary Search Tree (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W277 Read "Scale From Zero To Millions Of Users" and write a one-page summary from memory afterwards.
- [ ] W278 Redo: Serialize and Deserialize a Binary Tree (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W279 Read "Back-of-the-envelope Estimation" and write a one-page summary from memory afterwards.
- [ ] W280 Redo: Design a Trie (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W281 Read "A Framework For System Design Interviews" and write a one-page summary from memory afterwards.

### C2. Design A Rate Limiter

- [ ] W282 Redo: Insert and Search Words with Wildcards (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W283 Design A Rate Limiter: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W284 Redo: Find All Words on a Board (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W285 Design A Rate Limiter: read the chapter and list where it differs from your design and why.
- [ ] W286 Redo: Graph Deep Copy (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W287 Topic: token bucket and sliding-window counters (1 of 2). Write the version that fails.
- [ ] W288 Redo: Count Islands (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W289 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C3. Design Consistent Hashing

- [ ] W290 Redo: Matrix Infection (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W291 Design Consistent Hashing: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W292 Redo: Bipartite Graph Validation (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W293 Design Consistent Hashing: read the chapter and list where it differs from your design and why.
- [ ] W294 Redo: Longest Increasing Path (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W295 Topic: a hash ring with virtual nodes (1 of 2). Write the version that fails.
- [ ] W296 Redo: Shortest Transformation Sequence (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W297 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C4. Design A Key-value Store

- [ ] W298 Redo: Merging Communities (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W299 Design A Key-value Store: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W300 Redo: Prerequisites (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W301 Design A Key-value Store: read the chapter and list where it differs from your design and why.
- [ ] W302 Redo: Shortest Path (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W303 Topic: quorum reads and writes with vector clocks (1 of 2). Write the version that fails.
- [ ] W304 Redo: Connect the Dots (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W305 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C5. Design A Unique ID Generator In Distributed Systems

- [ ] W306 Redo: Find All Permutations (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W307 Design A Unique ID Generator In Distributed Systems: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W308 Redo: Find All Subsets (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W309 Design A Unique ID Generator In Distributed Systems: read the chapter and list where it differs from your design and why.
- [ ] W310 Redo: N Queens (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W311 Topic: a Snowflake-style identifier (1 of 2). Write the version that fails.
- [ ] W312 Redo: Combinations of a Sum (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W313 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C6. Design A URL Shortener

- [ ] W314 Redo: Phone Keypad Combinations (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W315 Design A URL Shortener: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W316 Redo: Climbing Stairs (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W317 Design A URL Shortener: read the chapter and list where it differs from your design and why.
- [ ] W318 Redo: Minimum Coin Combination (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W319 Topic: base-62 encoding and collision handling (1 of 2). Write the version that fails.
- [ ] W320 Redo: Matrix Pathways (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W321 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C7. Design A Web Crawler

- [ ] W322 Redo: Neighborhood Burglary (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W323 Design A Web Crawler: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W324 Redo: Longest Common Subsequence (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W325 Design A Web Crawler: read the chapter and list where it differs from your design and why.
- [ ] W326 Redo: Longest Palindrome in a String (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W327 Topic: a bloom filter for seen URLs (1 of 2). Write the version that fails.
- [ ] W328 Redo: Maximum Subarray Sum (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W329 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C8. Design A Notification System

- [ ] W330 Redo: 0/1 Knapsack (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W331 Design A Notification System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W332 Redo: Largest Square in a Matrix (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W333 Design A Notification System: read the chapter and list where it differs from your design and why.
- [ ] W334 Redo: Jump to the End (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W335 Topic: retry with backoff and de-duplication (1 of 2). Write the version that fails.
- [ ] W336 Redo: Gas Stations (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W337 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C9. Design A News Feed System

- [ ] W338 Redo: Candies (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W339 Design A News Feed System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W340 Redo: Sort Linked List (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W341 Design A News Feed System: read the chapter and list where it differs from your design and why.
- [ ] W342 Redo: Sort Array (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W343 Topic: fan-out on write against fan-out on read (1 of 2). Write the version that fails.
- [ ] W344 Redo: Kth Largest Integer (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W345 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C10. Design A Chat System

- [ ] W346 Redo: Dutch National Flag (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W347 Design A Chat System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W348 Redo: Hamming Weights of Integers (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W349 Design A Chat System: read the chapter and list where it differs from your design and why.
- [ ] W350 Redo: Lonely Integer (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W351 Topic: message ordering and delivery acknowledgements (1 of 2). Write the version that fails.
- [ ] W352 Redo: Swap Odd and Even Bits (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W353 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C11. Design A Search Autocomplete System

- [ ] W354 Redo: Spiral Traversal (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W355 Design A Search Autocomplete System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W356 Redo: Reverse 32-Bit Integer (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W357 Design A Search Autocomplete System: read the chapter and list where it differs from your design and why.
- [ ] W358 Redo: Maximum Collinear Points (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W359 Topic: a trie with top-k cached per node (1 of 2). Write the version that fails.
- [ ] W360 Redo: The Josephus Problem (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W361 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C12. Design YouTube

- [ ] W362 Redo: Triangle Numbers (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W363 Design YouTube: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W364 Redo: Pair Sum - Sorted (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W365 Design YouTube: read the chapter and list where it differs from your design and why.
- [ ] W366 Redo: Triplet Sum (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W367 Topic: chunked upload and resumable transfer (1 of 2). Write the version that fails.
- [ ] W368 Redo: Is Palindrome Valid (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W369 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C13. Design Google Drive

- [ ] W370 Redo: Largest Container (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W371 Design Google Drive: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W372 Redo: Shift Zeros to the End (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W373 Design Google Drive: read the chapter and list where it differs from your design and why.
- [ ] W374 Redo: Next Lexicographical Sequence (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W375 Topic: block-level delta sync (1 of 2). Write the version that fails.
- [ ] W376 Redo: Pair Sum - Unsorted (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W377 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C14. Proximity Service

- [ ] W378 Redo: Verify Sudoku Board (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W379 Proximity Service: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W380 Redo: Zero Striping (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W381 Proximity Service: read the chapter and list where it differs from your design and why.
- [ ] W382 Redo: Longest Chain of Consecutive Numbers (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W383 Topic: geohash and quadtree (1 of 2). Write the version that fails.
- [ ] W384 Redo: Geometric Sequence Triplets (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W385 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C15. Nearby Friends

- [ ] W386 Redo: Linked List Reversal (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W387 Nearby Friends: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W388 Redo: Remove the Kth Last Node From a Linked List (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W389 Nearby Friends: read the chapter and list where it differs from your design and why.
- [ ] W390 Redo: Linked List Intersection (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W391 Topic: publish and subscribe channels (1 of 2). Write the version that fails.
- [ ] W392 Redo: LRU Cache (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W393 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C16. Google Maps

- [ ] W394 Redo: Palindromic Linked List (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W395 Google Maps: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W396 Redo: Flatten a Multi-Level Linked List (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W397 Google Maps: read the chapter and list where it differs from your design and why.
- [ ] W398 Redo: Linked List Loop (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W399 Topic: A* over a road graph (1 of 2). Write the version that fails.
- [ ] W400 Redo: Linked List Midpoint (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W401 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C17. Distributed Message Queue

- [ ] W402 Redo: Happy Number (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W403 Distributed Message Queue: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W404 Redo: Substring Anagrams (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W405 Distributed Message Queue: read the chapter and list where it differs from your design and why.
- [ ] W406 Redo: Longest Substring With Unique Characters (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W407 Topic: an append-only log with offsets (1 of 2). Write the version that fails.
- [ ] W408 Redo: Longest Uniform Substring After Replacements (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W409 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C18. Metrics Monitoring and Alerting System

- [ ] W410 Redo: Find the Insertion Index (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W411 Metrics Monitoring and Alerting System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W412 Redo: First and Last Occurrences of a Number (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W413 Metrics Monitoring and Alerting System: read the chapter and list where it differs from your design and why.
- [ ] W414 Redo: Cutting Wood (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W415 Topic: time-series storage and downsampling (1 of 2). Write the version that fails.
- [ ] W416 Redo: Find the Target in a Rotated Sorted Array (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W417 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C19. Ad Click Event Aggregation

- [ ] W418 Redo: Find the Median From Two Sorted Arrays (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W419 Ad Click Event Aggregation: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W420 Redo: Matrix Search (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W421 Ad Click Event Aggregation: read the chapter and list where it differs from your design and why.
- [ ] W422 Redo: Local Maxima in Array (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W423 Topic: windowed stream aggregation (1 of 2). Write the version that fails.
- [ ] W424 Redo: Weighted Random Selection (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W425 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C20. Hotel Reservation System

- [ ] W426 Redo: Valid Parenthesis Expression (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W427 Hotel Reservation System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W428 Redo: Next Largest Number to the Right (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W429 Hotel Reservation System: read the chapter and list where it differs from your design and why.
- [ ] W430 Redo: Evaluate Expression (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W431 Topic: optimistic locking against double booking (1 of 2). Write the version that fails.
- [ ] W432 Redo: Repeated Removal of Adjacent Duplicates (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W433 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C21. Distributed Email Service

- [ ] W434 Redo: Implement a Queue using Stacks (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W435 Distributed Email Service: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W436 Redo: Maximums of Sliding Window (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W437 Distributed Email Service: read the chapter and list where it differs from your design and why.
- [ ] W438 Redo: K Most Frequent Strings (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W439 Topic: an inverted index for mail search (1 of 2). Write the version that fails.
- [ ] W440 Redo: Combine Sorted Linked Lists (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W441 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C22. S3-like Object Storage

- [ ] W442 Redo: Median of an Integer Stream (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W443 S3-like Object Storage: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W444 Redo: Sort a K-Sorted Array (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W445 S3-like Object Storage: read the chapter and list where it differs from your design and why.
- [ ] W446 Redo: Merge Overlapping Intervals (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W447 Topic: erasure coding against replication (1 of 2). Write the version that fails.
- [ ] W448 Redo: Identify All Interval Overlaps (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W449 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C23. Real-time Gaming Leaderboard

- [ ] W450 Redo: Largest Overlap of Intervals (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W451 Real-time Gaming Leaderboard: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W452 Redo: Sum Between Range (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W453 Real-time Gaming Leaderboard: read the chapter and list where it differs from your design and why.
- [ ] W454 Redo: K-Sum Subarrays (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W455 Topic: a skip list as a sorted set (1 of 2). Write the version that fails.
- [ ] W456 Redo: Product Array Without Current Element (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W457 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C24. Payment System

- [ ] W458 Redo: Invert Binary Tree (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W459 Payment System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W460 Redo: Balanced Binary Tree Validation (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W461 Payment System: read the chapter and list where it differs from your design and why.
- [ ] W462 Redo: Rightmost Nodes of a Binary Tree (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W463 Topic: idempotency keys and a double-entry ledger (1 of 2). Write the version that fails.
- [ ] W464 Redo: Widest Binary Tree Level (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W465 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C25. Digital Wallet

- [ ] W466 Redo: Binary Search Tree Validation (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W467 Digital Wallet: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W468 Redo: Lowest Common Ancestor (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W469 Digital Wallet: read the chapter and list where it differs from your design and why.
- [ ] W470 Redo: Build Binary Tree From Preorder and Inorder Traversals (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W471 Topic: sagas against two-phase commit (1 of 2). Write the version that fails.
- [ ] W472 Redo: Maximum Sum of a Continuous Path in a Binary Tree (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W473 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C26. Stock Exchange

- [ ] W474 Redo: Binary Tree Symmetry (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W475 Stock Exchange: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W476 Redo: Binary Tree Columns (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W477 Stock Exchange: read the chapter and list where it differs from your design and why.
- [ ] W478 Redo: Kth Smallest Number in a Binary Search Tree (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W479 Topic: an order book and matching engine (1 of 2). Write the version that fails.
- [ ] W480 Redo: Serialize and Deserialize a Binary Tree (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W481 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

## Weekends, phase 0: harnesses, data, blog

- [ ] P001 Settle the open decisions: employer policy, licence, repository name and visibility, language for phases 0 and 1, the working agreement.
- [ ] P002 Create the monorepo with its top-level layout, CI, the plan file and `decisions/`. Create the GitHub project with phase 0 broken into issues.
- [ ] P003 Read DDIA chapter 1. Write half a page of notes on which trade-offs the platform will have to make.
- [ ] P004 Load generator, closed loop: N workers each sending a request and waiting, against a stub server.
- [ ] P005 Latency recording in the harness: a histogram reporting p50, p99 and p999.
- [ ] P006 Open-loop mode: requests sent at a fixed arrival rate whether or not replies have come back.
- [ ] P007 Read DDIA chapter 2.
- [ ] P008 Overload experiment: run closed and open loop against a deliberately slow server. Run each twice and check p99 agrees within a few percent.
- [ ] P009 Write decision record 001, load model: closed or open loop.
- [ ] P010 Install Pyserini and run its MS MARCO passage BM25 baseline (about 8 GB of RAM, 15 GB of disk). Record the score.
- [ ] P011 Read the BEIR reference models paper. Download two BEIR datasets and record size and download time.
- [ ] P012 Relevance harness: load queries and judgements, compute recall and nDCG at 10.
- [ ] P013 Reproduce the toolkit's BM25 score with your harness from its run file. Write decision record 002, test collection.
- [ ] P014 Clone Lucene, build it and run its tests, following the contributing guide.
- [ ] P015 Set up luceneutil and complete one local benchmark run. No pull request yet.
- [ ] P016 Publish on this site: the project introduction and decision records 001 and 002 (Claude wires the new section). Set up the RSS feed and email list.
- [ ] P017 Phase 0 retrospective. Tick the phase 0 checklist. Approve or edit the LinkedIn introduction draft. Break phase 1 into issues.

## Weekends, phase 1: storage and lexical search

- [ ] P018 Read the FoundationDB summary's simulation section and start DDIA chapter 4.
- [ ] P019 The simulation layer first: interfaces for clock, disk and network, driven by one seeded scheduler.
- [ ] P020 Write-ahead log: a versioned record format, append and sync through the disk interface.
- [ ] P021 Recovery by replaying the log. A simulated kill during writes, replayed from its seed.
- [ ] P022 Memtable (a skip list) with put, get and delete markers.
- [ ] P023 Flush the memtable to a sorted file with a block index.
- [ ] P024 Read path across the memtable and sorted files, newest first, with a bloom filter per file.
- [ ] P025 Read the LSM-tree paper and the first week of Mini-LSM. Note where your design differs.
- [ ] P026 Leveled compaction.
- [ ] P027 Tiered compaction behind the same interface.
- [ ] P028 Measure write, read and space amplification for both compaction strategies.
- [ ] P029 Write decision record 003, compaction: leveled or tiered.
- [ ] P030 A B-tree store behind the same interface as the LSM engine (an existing library is allowed here).
- [ ] P031 Measure write throughput, read latency and space for both. Write decision record 004, storage structure.
- [ ] P032 Read DDIA chapter 5.
- [ ] P033 Change the log and segment formats and still read the old files.
- [ ] P034 The phase 1 crash test: kill during writes, no acknowledged data lost, replay exact from the seed.
- [ ] P035 Read DDIA chapter 3. Analyser and an in-memory inverted index in the engine.
- [ ] P036 Write the index as an immutable segment with variable-byte posting lists.
- [ ] P037 BM25 scoring by scoring every matching document.
- [ ] P038 Check your ranking against the phase 0 baseline with the relevance harness.
- [ ] P039 PForDelta-style and bitmap posting compression behind the same interface.
- [ ] P040 Measure index size and decode speed. Write decision record 005, posting compression.
- [ ] P041 Read the Block-Max WAND paper and the paper on how it reached Lucene.
- [ ] P042 WAND top-k evaluation.
- [ ] P043 Block-Max WAND.
- [ ] P044 Measure query latency at k of 10 and 1,000 for all three. Write decision record 006, top-k evaluation.
- [ ] P045 Phrase queries and filter queries.
- [ ] P046 A small query language parsed and compiled to an execution plan.
- [ ] P047 Find and prepare your first Lucene pull request: a test, a documentation fix or a luceneutil task.
- [ ] P048 Open the pull request. Note the date for a friendly reminder if there is no reply.
- [ ] P049 Tick the phase 1 checklist and write the phase 1 retrospective.
- [ ] P050 Checkpoint: run `python3 scripts/progress.py`, compare both lists with the plan, and break phase 2 into issues.

Later phases are itemised when the phase before them ends; their themes are in [roadmap.md](roadmap.md).
