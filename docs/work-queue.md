# Work queue

Drafted by Claude on 2026-11-28 from Michael's answers. A draft until he confirms it. The overview is in [roadmap.md](roadmap.md).

Two ordered lists and no dates. Each sitting takes the first unticked item of its list. A missed day is just a missed day: nothing is rescheduled.

- **Weekday list (`W`):** interview preparation, one item per one-hour sitting, Monday to Friday. Michael writes the code and Claude walks him through it. Claude drafts each article from the topic's `NOTES.md` outside the hour.
- **Weekend list (`P`):** the search platform and open-source work, in its own repository. One item is about half a weekend.
- **Marking an item done:** tick it and add the date, like `- [x] W001 Problem: Pair Sum - Sorted (Easy) (done 2026-11-30)`. `python3 scripts/progress.py` reads those dates and reports the pace and where it leads.
- Every question asked during a sitting goes into the topic's `NOTES.md` the same day.

A **Problem** item is one course exercise, solved in `challenges/` with a line on why the pattern fits. A **Review** item redoes an earlier problem cold against a 30-minute timer. A **Topic** item builds the data structure or algorithm the chapter rests on, starting from the version that fails.

Problem and chapter titles were read from the course pages on 2026-11-28. The Review items, and the topic suggested for each system design chapter, are Claude's additions, not the courses'.

## Weekdays, stage A: coding patterns with their data structures and algorithms

### A1. Two Pointers

- [ ] W001 Problem: Pair Sum - Sorted (Easy)
- [ ] W002 Problem: Triplet Sum (Medium)
- [ ] W003 Problem: Is Palindrome Valid (Easy)
- [ ] W004 Problem: Largest Container (Medium)
- [ ] W005 Problem: Shift Zeros to the End (Easy)
- [ ] W006 Problem: Next Lexicographical Sequence (Medium)
- [ ] W007 Review: redo the problem from this chapter that took longest, cold and timed.
- [ ] W008 Topic: Dynamic array (1 of 3). Scaffold with `scripts/new-topic.sh`. Write the version that fails: an array that grows by one slot per append, with a test counting the copies.
- [ ] W009 Topic: Dynamic array (2 of 3). Doubling growth, insert and remove with shifting, bounds checks. Unit and property tests against `ArrayList`.
- [ ] W010 Topic: Dynamic array (3 of 3). Record the append-with-resize scenario for the animation. Read `ArrayList.grow` at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A2. Hash Maps And Sets

- [ ] W011 Problem: Pair Sum - Unsorted (Easy)
- [ ] W012 Problem: Verify Sudoku Board (Medium)
- [ ] W013 Problem: Zero Striping (Medium)
- [ ] W014 Problem: Longest Chain of Consecutive Numbers (Medium)
- [ ] W015 Problem: Geometric Sequence Triplets (Medium)
- [ ] W016 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W017 Topic: Open-addressing hash set (1 of 3). Reread the published hash map article first. Write the version that fails: linear probing where remove just empties the slot, with a test that loses a key.
- [ ] W018 Topic: Open-addressing hash set (2 of 3). Tombstones, load factor, resize. Property tests against `HashSet`.
- [ ] W019 Topic: Open-addressing hash set (3 of 3). JMH run against the chained hash map already published. Record a probe-sequence scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A3. Linked Lists

- [ ] W020 Problem: Linked List Reversal (Easy)
- [ ] W021 Problem: Remove the Kth Last Node From a Linked List (Medium)
- [ ] W022 Problem: Linked List Intersection (Easy)
- [ ] W023 Problem: LRU Cache (Hard)
- [ ] W024 Problem: Palindromic Linked List (Easy)
- [ ] W025 Problem: Flatten a Multi-Level Linked List (Medium)
- [ ] W026 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W027 Topic: Linked list (1 of 2). Write the version that fails: a queue on an array that shifts every element on each remove from the front, with a test counting the moves. Then a singly linked list with a tail pointer.
- [ ] W028 Topic: Linked list (2 of 2). Doubly linked list with a sentinel node: insert, remove and iterate, with tests against `LinkedList`. Read `LinkedList.unlink` at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] W029 Topic: LRU cache (1 of 2). Write the version that fails: recency kept in a plain list, so every `get` scans it. Then the hash map plus doubly linked list version, constant time, with tests.
- [ ] W030 Topic: LRU cache (2 of 2). Read `LinkedHashMap` access order at a pinned JDK tag. Record an eviction scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A4. Fast And Slow Pointers

- [ ] W031 Problem: Linked List Loop (Easy)
- [ ] W032 Problem: Linked List Midpoint (Easy)
- [ ] W033 Problem: Happy Number (Medium)
- [ ] W034 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W035 Topic: Cycle detection (1 of 2). Write the version that fails: a visited set that costs memory per node. Then Floyd's tortoise and hare, with tests, and the proof of where the pointers meet written in your own words in `NOTES.md`.
- [ ] W036 Topic: Cycle detection (2 of 2). Find the start of the cycle. Record a scenario of the two pointers. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A5. Sliding Window

- [ ] W037 Problem: Substring Anagrams (Medium)
- [ ] W038 Problem: Longest Substring With Unique Characters (Medium)
- [ ] W039 Problem: Longest Uniform Substring After Replacements (Hard)
- [ ] W040 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W041 Topic: Ring buffer and deque (1 of 2). Write the version that fails: a window kept in a list that is copied on every slide. Then a fixed ring buffer with head and tail indices, with tests.
- [ ] W042 Topic: Ring buffer and deque (2 of 2). Growable ring-buffer deque. Property tests against `ArrayDeque`; read `ArrayDeque` at a pinned JDK tag. Record a wrap-around scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A6. Binary Search

- [ ] W043 Problem: Find the Insertion Index (Easy)
- [ ] W044 Problem: First and Last Occurrences of a Number (Medium)
- [ ] W045 Problem: Cutting Wood (Medium)
- [ ] W046 Problem: Find the Target in a Rotated Sorted Array (Medium)
- [ ] W047 Problem: Find the Median From Two Sorted Arrays (Hard)
- [ ] W048 Problem: Matrix Search (Medium)
- [ ] W049 Problem: Local Maxima in Array (Medium)
- [ ] W050 Problem: Weighted Random Selection (Medium)
- [ ] W051 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W052 Topic: Binary search and its invariants (1 of 3). Write the versions that fail: the midpoint that overflows and the loop that never ends, each pinned by a test.
- [ ] W053 Topic: Binary search and its invariants (2 of 3). Lower bound, upper bound and search-on-the-answer, each with its invariant written down. Property tests against a linear scan.
- [ ] W054 Topic: Binary search and its invariants (3 of 3). Read `Arrays.binarySearch` at a pinned JDK tag. Record a scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A7. Stacks

- [ ] W055 Problem: Valid Parenthesis Expression (Easy)
- [ ] W056 Problem: Next Largest Number to the Right (Medium)
- [ ] W057 Problem: Evaluate Expression (Hard)
- [ ] W058 Problem: Repeated Removal of Adjacent Duplicates (Easy)
- [ ] W059 Problem: Implement a Queue using Stacks (Medium)
- [ ] W060 Problem: Maximums of Sliding Window (Hard)
- [ ] W061 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W062 Topic: Stack, queue and the monotonic stack (1 of 3). Array-backed stack and a queue from two stacks, with the amortised cost shown by a test that counts moves.
- [ ] W063 Topic: Stack, queue and the monotonic stack (2 of 3). Write the version that fails: next-greater-element with two nested loops. Then the monotonic stack, and the monotonic deque for window maximums. Property tests against the nested loops.
- [ ] W064 Topic: Stack, queue and the monotonic stack (3 of 3). Record a scenario of the stack popping. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A8. Heaps

- [ ] W065 Problem: K Most Frequent Strings (Medium)
- [ ] W066 Problem: Combine Sorted Linked Lists (Medium)
- [ ] W067 Problem: Median of an Integer Stream (Hard)
- [ ] W068 Problem: Sort a K-Sorted Array (Medium)
- [ ] W069 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W070 Topic: Binary heap (1 of 3). Write the version that fails: top-k by sorting everything. JMH run to record the cost.
- [ ] W071 Topic: Binary heap (2 of 3). Array heap: sift up, sift down, heapify, and a bounded heap for top-k. Property tests against sorting.
- [ ] W072 Topic: Binary heap (3 of 3). Read `PriorityQueue.siftDown` at a pinned JDK tag. Record a sift-down scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A9. Intervals

- [ ] W073 Problem: Merge Overlapping Intervals (Medium)
- [ ] W074 Problem: Identify All Interval Overlaps (Medium)
- [ ] W075 Problem: Largest Overlap of Intervals (Medium)
- [ ] W076 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W077 Topic: Sweep line (1 of 2). Write the version that fails: comparing every pair of intervals. Then sort by start and sweep, with tests.
- [ ] W078 Topic: Sweep line (2 of 2). Maximum overlap by sweeping start and end events. Property tests against the pairwise version. Record a sweep scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A10. Prefix Sums

- [ ] W079 Problem: Sum Between Range (Easy)
- [ ] W080 Problem: K-Sum Subarrays (Medium)
- [ ] W081 Problem: Product Array Without Current Element (Medium)
- [ ] W082 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W083 Topic: Prefix sums and the Fenwick tree (1 of 2). Prefix-sum array and difference array, with tests. Then the version that fails: a prefix array rebuilt on every update.
- [ ] W084 Topic: Prefix sums and the Fenwick tree (2 of 2). Fenwick tree: point update and range query. Property tests against the naive array. Record an update scenario showing which cells change. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A11. Trees

- [ ] W085 Problem: Invert Binary Tree (Easy)
- [ ] W086 Problem: Balanced Binary Tree Validation (Easy)
- [ ] W087 Problem: Rightmost Nodes of a Binary Tree (Medium)
- [ ] W088 Problem: Widest Binary Tree Level (Medium)
- [ ] W089 Problem: Binary Search Tree Validation (Medium)
- [ ] W090 Problem: Lowest Common Ancestor (Medium)
- [ ] W091 Problem: Build Binary Tree From Preorder and Inorder Traversals (Medium)
- [ ] W092 Problem: Maximum Sum of a Continuous Path in a Binary Tree (Hard)
- [ ] W093 Problem: Binary Tree Symmetry (Medium)
- [ ] W094 Problem: Binary Tree Columns (Medium)
- [ ] W095 Problem: Kth Smallest Number in a Binary Search Tree (Medium)
- [ ] W096 Problem: Serialize and Deserialize a Binary Tree (Medium)
- [ ] W097 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W098 Topic: Binary tree traversal (1 of 2). Write the version that fails: recursive traversal on a tree shaped like a long path, which overflows the stack. Then iterative preorder, inorder and postorder with an explicit stack.
- [ ] W099 Topic: Binary tree traversal (2 of 2). Level-order traversal with a queue. Tests that all four orders match the recursive ones on small trees. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] W100 Topic: Binary search tree and balancing (1 of 3). Write the version that fails: a plain binary search tree fed sorted input, with a test showing its height equals its size.
- [ ] W101 Topic: Binary search tree and balancing (2 of 3). AVL insert with rotations. Property test on the height invariant and against `TreeMap`.
- [ ] W102 Topic: Binary search tree and balancing (3 of 3). Record a rotation scenario. Read how `TreeMap` rebalances (red-black) at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A12. Tries

- [ ] W103 Problem: Design a Trie (Medium)
- [ ] W104 Problem: Insert and Search Words with Wildcards (Medium)
- [ ] W105 Problem: Find All Words on a Board (Hard)
- [ ] W106 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W107 Topic: Trie (1 of 3). Write the version that fails: prefix search over a hash set, which has to scan every key.
- [ ] W108 Topic: Trie (2 of 3). Trie: insert, search and prefix iteration, with tests.
- [ ] W109 Topic: Trie (3 of 3). Measure memory for array children against map children. Record an insert scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A13. Graphs

- [ ] W110 Problem: Graph Deep Copy (Medium)
- [ ] W111 Problem: Count Islands (Medium)
- [ ] W112 Problem: Matrix Infection (Medium)
- [ ] W113 Problem: Bipartite Graph Validation (Medium)
- [ ] W114 Problem: Longest Increasing Path (Medium)
- [ ] W115 Problem: Shortest Transformation Sequence (Hard)
- [ ] W116 Problem: Merging Communities (Hard)
- [ ] W117 Problem: Prerequisites (Medium)
- [ ] W118 Problem: Shortest Path (Hard)
- [ ] W119 Problem: Connect the Dots (Medium)
- [ ] W120 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W121 Topic: Graph representations and traversal (1 of 3). Write the versions that fail: an adjacency matrix on a sparse graph (memory), and recursive depth-first search on a long path (stack overflow).
- [ ] W122 Topic: Graph representations and traversal (2 of 3). Adjacency list, iterative breadth-first and depth-first search. Tests.
- [ ] W123 Topic: Graph representations and traversal (3 of 3). Record a breadth-first scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] W124 Topic: Topological sort (1 of 2). Write the version that fails: ordering tasks by repeatedly scanning for one with no unmet prerequisite. Then Kahn's algorithm, with cycle detection and tests.
- [ ] W125 Topic: Topological sort (2 of 2). The depth-first version. Property test that both give a valid order. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] W126 Topic: Union-find (1 of 2). Write the version that fails: relabelling every member on each merge. Then union by size with path compression, with a test counting steps.
- [ ] W127 Topic: Union-find (2 of 2). Kruskal's minimum spanning tree on top of it. Record a merge scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] W128 Topic: Shortest paths (1 of 2). Write the version that fails: breadth-first search on a weighted graph, with a test where it returns the wrong path. Then Dijkstra with the heap from the heaps topic.
- [ ] W129 Topic: Shortest paths (2 of 2). Tests against a brute-force search on small graphs, and a test showing why negative edges break it. Record a scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A14. Backtracking

- [ ] W130 Problem: Find All Permutations (Medium)
- [ ] W131 Problem: Find All Subsets (Medium)
- [ ] W132 Problem: N Queens (Hard)
- [ ] W133 Problem: Combinations of a Sum (Medium)
- [ ] W134 Problem: Phone Keypad Combinations (Medium)
- [ ] W135 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W136 Topic: Backtracking (1 of 2). Write the version that fails: generating every candidate and filtering afterwards, with a test counting candidates. Then choose, explore, undo with pruning.
- [ ] W137 Topic: Backtracking (2 of 2). Record a scenario of the search tree for N queens on a small board. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A15. Dynamic Programming

- [ ] W138 Problem: Climbing Stairs (Easy)
- [ ] W139 Problem: Minimum Coin Combination (Medium)
- [ ] W140 Problem: Matrix Pathways (Medium)
- [ ] W141 Problem: Neighborhood Burglary (Medium)
- [ ] W142 Problem: Longest Common Subsequence (Hard)
- [ ] W143 Problem: Longest Palindrome in a String (Medium)
- [ ] W144 Problem: Maximum Subarray Sum (Medium)
- [ ] W145 Problem: 0/1 Knapsack (Hard)
- [ ] W146 Problem: Largest Square in a Matrix (Medium)
- [ ] W147 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W148 Topic: Dynamic programming, through edit distance (1 of 3). Write the version that fails: plain recursion, with a test counting the calls.
- [ ] W149 Topic: Dynamic programming, through edit distance (2 of 3). Memoised, tabulated and two-row versions. Property test that all three agree.
- [ ] W150 Topic: Dynamic programming, through edit distance (3 of 3). Record the table filling in. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A16. Greedy

- [ ] W151 Problem: Jump to the End (Medium)
- [ ] W152 Problem: Gas Stations (Hard)
- [ ] W153 Problem: Candies (Medium)
- [ ] W154 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W155 Topic: Greedy algorithms and the exchange argument (1 of 2). Interval scheduling: write the greedy choice that fails (shortest first), pinned by a counter-example test. Then earliest finish time.
- [ ] W156 Topic: Greedy algorithms and the exchange argument (2 of 2). Write the exchange argument for why it is optimal in `NOTES.md`. Property test against brute force on small inputs. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A17. Sort And Search

- [ ] W157 Problem: Sort Linked List (Medium)
- [ ] W158 Problem: Sort Array (Medium)
- [ ] W159 Problem: Kth Largest Integer (Medium)
- [ ] W160 Problem: Dutch National Flag (Medium)
- [ ] W161 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W162 Topic: Merge sort and quicksort (1 of 3). Write the version that fails: quicksort with the first element as pivot on sorted input, with a test counting comparisons.
- [ ] W163 Topic: Merge sort and quicksort (2 of 3). Merge sort, and quicksort with a random pivot and three-way partition. Property tests against `Arrays.sort`.
- [ ] W164 Topic: Merge sort and quicksort (3 of 3). Put what you did not verify about TimSort and dual-pivot quicksort under Loose ends. Record a partition scenario. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
- [ ] W165 Topic: Quickselect (1 of 2). Write the version that fails: sorting everything to find one element. Then quickselect, with a property test against sorting.
- [ ] W166 Topic: Quickselect (2 of 2). JMH run against the heap-based top-k. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A18. Bit Manipulation

- [ ] W167 Problem: Hamming Weights of Integers (Easy)
- [ ] W168 Problem: Lonely Integer (Easy)
- [ ] W169 Problem: Swap Odd and Even Bits (Medium)
- [ ] W170 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W171 Topic: Bit set (1 of 2). Write the version that fails: a `boolean[]`, with its memory per flag measured. Then a bit set on `long` words: set, clear, test, count.
- [ ] W172 Topic: Bit set (2 of 2). Union and intersection a word at a time. Property tests against `BitSet`; read `BitSet.wordIndex` at a pinned JDK tag. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### A19. Math And Geometry

- [ ] W173 Problem: Spiral Traversal (Medium)
- [ ] W174 Problem: Reverse 32-Bit Integer (Medium)
- [ ] W175 Problem: Maximum Collinear Points (Hard)
- [ ] W176 Problem: The Josephus Problem (Medium)
- [ ] W177 Problem: Triangle Numbers (Medium)
- [ ] W178 Review: redo one problem from an earlier chapter cold, timed, and note what slowed you down.
- [ ] W179 Topic: Integer overflow and exact arithmetic (1 of 2). Write the versions that fail: a reverse that overflows silently and a slope compared as a `double`. Pin each with a test.
- [ ] W180 Topic: Integer overflow and exact arithmetic (2 of 2). Fix them with `Math.addExact`-style checks and slopes as reduced fractions (greatest common divisor). Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

## Weekdays, stage B: object-oriented design

Starts when stage A is finished. Each design is attempted before its chapter is read, as it would be in an interview.

### B1. Foundations

- [ ] W181 Read chapters 1 and 2: what the interview is, and the framework.
- [ ] W182 Read chapter 3, OOP Fundamentals. Topic: write a `switch` on type that silently misses a newly added type, pinned by a test; then a sealed hierarchy so the compiler catches it.

### B2. Design a Parking Lot

- [ ] W183 Design a Parking Lot: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W184 Design a Parking Lot: implement your design in `oo-design/` with tests.
- [ ] W185 Design a Parking Lot: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W186 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W187 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B3. Design a Movie Ticket Booking System

- [ ] W188 Design a Movie Ticket Booking System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W189 Design a Movie Ticket Booking System: implement your design in `oo-design/` with tests.
- [ ] W190 Design a Movie Ticket Booking System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W191 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W192 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B4. Design a Unix File Search System

- [ ] W193 Design a Unix File Search System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W194 Design a Unix File Search System: implement your design in `oo-design/` with tests.
- [ ] W195 Design a Unix File Search System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W196 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W197 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B5. Design a Vending Machine

- [ ] W198 Design a Vending Machine: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W199 Design a Vending Machine: implement your design in `oo-design/` with tests.
- [ ] W200 Design a Vending Machine: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W201 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W202 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B6. Design an Elevator System

- [ ] W203 Design an Elevator System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W204 Design an Elevator System: implement your design in `oo-design/` with tests.
- [ ] W205 Design an Elevator System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W206 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W207 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B7. Design a Grocery Store System

- [ ] W208 Design a Grocery Store System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W209 Design a Grocery Store System: implement your design in `oo-design/` with tests.
- [ ] W210 Design a Grocery Store System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W211 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W212 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B8. Design a Tic Tac Toe Game

- [ ] W213 Design a Tic Tac Toe Game: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W214 Design a Tic Tac Toe Game: implement your design in `oo-design/` with tests.
- [ ] W215 Design a Tic Tac Toe Game: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W216 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W217 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B9. Design a Blackjack Game

- [ ] W218 Design a Blackjack Game: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W219 Design a Blackjack Game: implement your design in `oo-design/` with tests.
- [ ] W220 Design a Blackjack Game: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W221 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W222 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B10. Design a Shipping Locker System

- [ ] W223 Design a Shipping Locker System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W224 Design a Shipping Locker System: implement your design in `oo-design/` with tests.
- [ ] W225 Design a Shipping Locker System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W226 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W227 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B11. Design an ATM System

- [ ] W228 Design an ATM System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W229 Design an ATM System: implement your design in `oo-design/` with tests.
- [ ] W230 Design an ATM System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W231 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W232 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B12. Design a Restaurant Management System

- [ ] W233 Design a Restaurant Management System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W234 Design a Restaurant Management System: implement your design in `oo-design/` with tests.
- [ ] W235 Design a Restaurant Management System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.
- [ ] W236 Topic: the design pattern this chapter leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] W237 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

## Weekdays, stage C: system design

Starts when stage B is finished. The topic named for each chapter is a suggestion to confirm once the chapter has been read.

### C1. Foundations

- [ ] W238 Read "Scale From Zero To Millions Of Users" and write a one-page summary from memory afterwards.
- [ ] W239 Read "Back-of-the-envelope Estimation" and write a one-page summary from memory afterwards.
- [ ] W240 Read "A Framework For System Design Interviews" and write a one-page summary from memory afterwards.

### C2. Design A Rate Limiter

- [ ] W241 Design A Rate Limiter: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W242 Design A Rate Limiter: read the chapter and list where it differs from your design and why.
- [ ] W243 Topic: token bucket and sliding-window counters (1 of 2). Write the version that fails.
- [ ] W244 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C3. Design Consistent Hashing

- [ ] W245 Design Consistent Hashing: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W246 Design Consistent Hashing: read the chapter and list where it differs from your design and why.
- [ ] W247 Topic: a hash ring with virtual nodes (1 of 2). Write the version that fails.
- [ ] W248 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C4. Design A Key-value Store

- [ ] W249 Design A Key-value Store: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W250 Design A Key-value Store: read the chapter and list where it differs from your design and why.
- [ ] W251 Topic: quorum reads and writes with vector clocks (1 of 2). Write the version that fails.
- [ ] W252 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C5. Design A Unique ID Generator In Distributed Systems

- [ ] W253 Design A Unique ID Generator In Distributed Systems: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W254 Design A Unique ID Generator In Distributed Systems: read the chapter and list where it differs from your design and why.
- [ ] W255 Topic: a Snowflake-style identifier (1 of 2). Write the version that fails.
- [ ] W256 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C6. Design A URL Shortener

- [ ] W257 Design A URL Shortener: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W258 Design A URL Shortener: read the chapter and list where it differs from your design and why.
- [ ] W259 Topic: base-62 encoding and collision handling (1 of 2). Write the version that fails.
- [ ] W260 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C7. Design A Web Crawler

- [ ] W261 Design A Web Crawler: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W262 Design A Web Crawler: read the chapter and list where it differs from your design and why.
- [ ] W263 Topic: a bloom filter for seen URLs (1 of 2). Write the version that fails.
- [ ] W264 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C8. Design A Notification System

- [ ] W265 Design A Notification System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W266 Design A Notification System: read the chapter and list where it differs from your design and why.
- [ ] W267 Topic: retry with backoff and de-duplication (1 of 2). Write the version that fails.
- [ ] W268 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C9. Design A News Feed System

- [ ] W269 Design A News Feed System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W270 Design A News Feed System: read the chapter and list where it differs from your design and why.
- [ ] W271 Topic: fan-out on write against fan-out on read (1 of 2). Write the version that fails.
- [ ] W272 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C10. Design A Chat System

- [ ] W273 Design A Chat System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W274 Design A Chat System: read the chapter and list where it differs from your design and why.
- [ ] W275 Topic: message ordering and delivery acknowledgements (1 of 2). Write the version that fails.
- [ ] W276 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C11. Design A Search Autocomplete System

- [ ] W277 Design A Search Autocomplete System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W278 Design A Search Autocomplete System: read the chapter and list where it differs from your design and why.
- [ ] W279 Topic: a trie with top-k cached per node (1 of 2). Write the version that fails.
- [ ] W280 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C12. Design YouTube

- [ ] W281 Design YouTube: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W282 Design YouTube: read the chapter and list where it differs from your design and why.
- [ ] W283 Topic: chunked upload and resumable transfer (1 of 2). Write the version that fails.
- [ ] W284 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C13. Design Google Drive

- [ ] W285 Design Google Drive: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W286 Design Google Drive: read the chapter and list where it differs from your design and why.
- [ ] W287 Topic: block-level delta sync (1 of 2). Write the version that fails.
- [ ] W288 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C14. Proximity Service

- [ ] W289 Proximity Service: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W290 Proximity Service: read the chapter and list where it differs from your design and why.
- [ ] W291 Topic: geohash and quadtree (1 of 2). Write the version that fails.
- [ ] W292 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C15. Nearby Friends

- [ ] W293 Nearby Friends: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W294 Nearby Friends: read the chapter and list where it differs from your design and why.
- [ ] W295 Topic: publish and subscribe channels (1 of 2). Write the version that fails.
- [ ] W296 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C16. Google Maps

- [ ] W297 Google Maps: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W298 Google Maps: read the chapter and list where it differs from your design and why.
- [ ] W299 Topic: A* over a road graph (1 of 2). Write the version that fails.
- [ ] W300 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C17. Distributed Message Queue

- [ ] W301 Distributed Message Queue: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W302 Distributed Message Queue: read the chapter and list where it differs from your design and why.
- [ ] W303 Topic: an append-only log with offsets (1 of 2). Write the version that fails.
- [ ] W304 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C18. Metrics Monitoring and Alerting System

- [ ] W305 Metrics Monitoring and Alerting System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W306 Metrics Monitoring and Alerting System: read the chapter and list where it differs from your design and why.
- [ ] W307 Topic: time-series storage and downsampling (1 of 2). Write the version that fails.
- [ ] W308 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C19. Ad Click Event Aggregation

- [ ] W309 Ad Click Event Aggregation: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W310 Ad Click Event Aggregation: read the chapter and list where it differs from your design and why.
- [ ] W311 Topic: windowed stream aggregation (1 of 2). Write the version that fails.
- [ ] W312 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C20. Hotel Reservation System

- [ ] W313 Hotel Reservation System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W314 Hotel Reservation System: read the chapter and list where it differs from your design and why.
- [ ] W315 Topic: optimistic locking against double booking (1 of 2). Write the version that fails.
- [ ] W316 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C21. Distributed Email Service

- [ ] W317 Distributed Email Service: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W318 Distributed Email Service: read the chapter and list where it differs from your design and why.
- [ ] W319 Topic: an inverted index for mail search (1 of 2). Write the version that fails.
- [ ] W320 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C22. S3-like Object Storage

- [ ] W321 S3-like Object Storage: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W322 S3-like Object Storage: read the chapter and list where it differs from your design and why.
- [ ] W323 Topic: erasure coding against replication (1 of 2). Write the version that fails.
- [ ] W324 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C23. Real-time Gaming Leaderboard

- [ ] W325 Real-time Gaming Leaderboard: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W326 Real-time Gaming Leaderboard: read the chapter and list where it differs from your design and why.
- [ ] W327 Topic: a skip list as a sorted set (1 of 2). Write the version that fails.
- [ ] W328 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C24. Payment System

- [ ] W329 Payment System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W330 Payment System: read the chapter and list where it differs from your design and why.
- [ ] W331 Topic: idempotency keys and a double-entry ledger (1 of 2). Write the version that fails.
- [ ] W332 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C25. Digital Wallet

- [ ] W333 Digital Wallet: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W334 Digital Wallet: read the chapter and list where it differs from your design and why.
- [ ] W335 Topic: sagas against two-phase commit (1 of 2). Write the version that fails.
- [ ] W336 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C26. Stock Exchange

- [ ] W337 Stock Exchange: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W338 Stock Exchange: read the chapter and list where it differs from your design and why.
- [ ] W339 Topic: an order book and matching engine (1 of 2). Write the version that fails.
- [ ] W340 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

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
