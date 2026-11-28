# Weekday plan

Drafted by Claude on 2026-11-28 from Michael's answers. A draft until he confirms it. The overview is in [roadmap.md](roadmap.md).

Monday to Friday, three hours a day, aimed at interview loops. Two ordered lists and no dates. A missed day is just a missed day: nothing is rescheduled. Saturday and Sunday have their own plan, [weekend-plan.md](weekend-plan.md).

- **Practice list (`W`), two hours a day.** Interview exercises, done as they would be in an interview. Every day starts with a coding problem, at least one. In stage A the second hour is a second problem, or finishing the first one properly: the edge cases, the complexity, a line on why the pattern fits. In stages B and C the first hour redoes an earlier problem cold and the second is design work.
- **Learning and blog list (`L`), one hour a day.** The data structure, algorithm, design pattern or system component behind the practice, built in this repo from the version that fails, and written up for the site. Michael writes the code and Claude walks him through it. Claude drafts each article from the topic's `NOTES.md` outside the hour.
- **The two lists keep in step.** A learning topic is not started before practice has finished the chapter it belongs to. If learning catches up, the hour goes on the article in hand or on another problem.
- **Marking an item done:** tick it and add the date, like `- [x] W001 Problem: Pair Sum - Sorted (Easy) (done 2026-11-30)`. `python3 scripts/progress.py` reads those dates and reports the pace and where it leads.
- Every question asked during a sitting goes into the topic's `NOTES.md` the same day.

Problem and chapter titles were read from the course pages on 2026-11-28. The Redo items, and the topic suggested for each system design chapter, are Claude's additions, not the courses'.

## Where this meets the weekend plan

The weekend plan is search and nothing else. Some of what it needs is built here on weekdays, and some of what weekdays cover is seen again in real search engines at the weekend. Build each thing once, in the plan named first, and link to it from the other.

| Built here on weekdays | Where the weekend plan uses it |
|---|---|
| Binary heap, quickselect (learning A8, A17) | Top-k collection of search results; WAND and Block-Max WAND |
| Binary search and its invariants (A6) | Skipping through sorted posting lists |
| Bit set (A18) | Filters and deleted-document sets in a segment |
| Trie (A12) | Term dictionaries; compare with Lucene's finite-state transducer |
| Balanced search tree (A11) | The B-tree store and the memtable |
| Merge sort (A17) | Merging segments and sorted runs in compaction |
| Hash set and bloom filter (A2, C: web crawler) | Skipping segments that cannot hold a key |
| Skip list (C: gaming leaderboard) | Memtable; skip data in posting lists |
| Inverted index (C: email service) | Weekend phase 1 builds the real one; the weekday item reuses it and writes the interview-level summary |
| Consistent hashing, quorums (C) | Weekend phase 3a, replication and sharding |
| Append-only log (C: message queue) | The write-ahead log in weekend phase 1 |

When a weekday item reaches something the weekend has already built, the weekday hour is spent on the article and the interview framing, not on building it again.

## Practice, stage A: coding patterns

One or two problems a day, each solved in `challenges/`.

### A1. Two Pointers

- [ ] W001 Problem: Pair Sum - Sorted (Easy)
- [ ] W002 Problem: Triplet Sum (Medium)
- [ ] W003 Problem: Is Palindrome Valid (Easy)
- [ ] W004 Problem: Largest Container (Medium)
- [ ] W005 Problem: Shift Zeros to the End (Easy)
- [ ] W006 Problem: Next Lexicographical Sequence (Medium)

### A2. Hash Maps And Sets

- [ ] W007 Problem: Pair Sum - Unsorted (Easy)
- [ ] W008 Problem: Verify Sudoku Board (Medium)
- [ ] W009 Problem: Zero Striping (Medium)
- [ ] W010 Problem: Longest Chain of Consecutive Numbers (Medium)
- [ ] W011 Problem: Geometric Sequence Triplets (Medium)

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

## Practice, stage B: object-oriented design

Starts when practice stage A is finished. The first hour of each day redoes one coding problem, in course order; the second is the design work. Each design is attempted before its chapter is read.

### B1. Foundations

- [ ] W102 Redo: Pair Sum - Sorted (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W103 Read chapters 1 and 2: what the interview is, and the framework.
- [ ] W104 Redo: Triplet Sum (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W105 Read chapter 3, OOP Fundamentals, and write a one-page summary from memory afterwards.

### B2. Design a Parking Lot

- [ ] W106 Redo: Is Palindrome Valid (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W107 Design a Parking Lot: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W108 Redo: Largest Container (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W109 Design a Parking Lot: implement your design in `oo-design/` with tests.
- [ ] W110 Redo: Shift Zeros to the End (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W111 Design a Parking Lot: read the chapter, list where its design differs from yours and why, and change your code where the book is right.

### B3. Design a Movie Ticket Booking System

- [ ] W112 Redo: Next Lexicographical Sequence (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W113 Design a Movie Ticket Booking System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W114 Redo: Pair Sum - Unsorted (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W115 Design a Movie Ticket Booking System: implement your design in `oo-design/` with tests.
- [ ] W116 Redo: Verify Sudoku Board (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W117 Design a Movie Ticket Booking System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.

### B4. Design a Unix File Search System

- [ ] W118 Redo: Zero Striping (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W119 Design a Unix File Search System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W120 Redo: Longest Chain of Consecutive Numbers (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W121 Design a Unix File Search System: implement your design in `oo-design/` with tests.
- [ ] W122 Redo: Geometric Sequence Triplets (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W123 Design a Unix File Search System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.

### B5. Design a Vending Machine

- [ ] W124 Redo: Linked List Reversal (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W125 Design a Vending Machine: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W126 Redo: Remove the Kth Last Node From a Linked List (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W127 Design a Vending Machine: implement your design in `oo-design/` with tests.
- [ ] W128 Redo: Linked List Intersection (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W129 Design a Vending Machine: read the chapter, list where its design differs from yours and why, and change your code where the book is right.

### B6. Design an Elevator System

- [ ] W130 Redo: LRU Cache (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W131 Design an Elevator System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W132 Redo: Palindromic Linked List (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W133 Design an Elevator System: implement your design in `oo-design/` with tests.
- [ ] W134 Redo: Flatten a Multi-Level Linked List (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W135 Design an Elevator System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.

### B7. Design a Grocery Store System

- [ ] W136 Redo: Linked List Loop (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W137 Design a Grocery Store System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W138 Redo: Linked List Midpoint (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W139 Design a Grocery Store System: implement your design in `oo-design/` with tests.
- [ ] W140 Redo: Happy Number (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W141 Design a Grocery Store System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.

### B8. Design a Tic Tac Toe Game

- [ ] W142 Redo: Substring Anagrams (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W143 Design a Tic Tac Toe Game: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W144 Redo: Longest Substring With Unique Characters (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W145 Design a Tic Tac Toe Game: implement your design in `oo-design/` with tests.
- [ ] W146 Redo: Longest Uniform Substring After Replacements (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W147 Design a Tic Tac Toe Game: read the chapter, list where its design differs from yours and why, and change your code where the book is right.

### B9. Design a Blackjack Game

- [ ] W148 Redo: Find the Insertion Index (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W149 Design a Blackjack Game: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W150 Redo: First and Last Occurrences of a Number (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W151 Design a Blackjack Game: implement your design in `oo-design/` with tests.
- [ ] W152 Redo: Cutting Wood (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W153 Design a Blackjack Game: read the chapter, list where its design differs from yours and why, and change your code where the book is right.

### B10. Design a Shipping Locker System

- [ ] W154 Redo: Find the Target in a Rotated Sorted Array (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W155 Design a Shipping Locker System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W156 Redo: Find the Median From Two Sorted Arrays (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W157 Design a Shipping Locker System: implement your design in `oo-design/` with tests.
- [ ] W158 Redo: Matrix Search (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W159 Design a Shipping Locker System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.

### B11. Design an ATM System

- [ ] W160 Redo: Local Maxima in Array (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W161 Design an ATM System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W162 Redo: Weighted Random Selection (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W163 Design an ATM System: implement your design in `oo-design/` with tests.
- [ ] W164 Redo: Valid Parenthesis Expression (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W165 Design an ATM System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.

### B12. Design a Restaurant Management System

- [ ] W166 Redo: Next Largest Number to the Right (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W167 Design a Restaurant Management System: without reading the chapter, write requirements and a class diagram in 45 minutes.
- [ ] W168 Redo: Evaluate Expression (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W169 Design a Restaurant Management System: implement your design in `oo-design/` with tests.
- [ ] W170 Redo: Repeated Removal of Adjacent Duplicates (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W171 Design a Restaurant Management System: read the chapter, list where its design differs from yours and why, and change your code where the book is right.

## Practice, stage C: system design

Starts when practice stage B is finished. The first hour is still one coding problem redone; when the list of 101 runs out it starts again.

### C1. Foundations

- [ ] W172 Redo: Implement a Queue using Stacks (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W173 Read "Scale From Zero To Millions Of Users" and write a one-page summary from memory afterwards.
- [ ] W174 Redo: Maximums of Sliding Window (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W175 Read "Back-of-the-envelope Estimation" and write a one-page summary from memory afterwards.
- [ ] W176 Redo: K Most Frequent Strings (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W177 Read "A Framework For System Design Interviews" and write a one-page summary from memory afterwards.

### C2. Design A Rate Limiter

- [ ] W178 Redo: Combine Sorted Linked Lists (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W179 Design A Rate Limiter: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W180 Redo: Median of an Integer Stream (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W181 Design A Rate Limiter: read the chapter and list where it differs from your design and why.

### C3. Design Consistent Hashing

- [ ] W182 Redo: Sort a K-Sorted Array (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W183 Design Consistent Hashing: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W184 Redo: Merge Overlapping Intervals (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W185 Design Consistent Hashing: read the chapter and list where it differs from your design and why.

### C4. Design A Key-value Store

- [ ] W186 Redo: Identify All Interval Overlaps (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W187 Design A Key-value Store: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W188 Redo: Largest Overlap of Intervals (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W189 Design A Key-value Store: read the chapter and list where it differs from your design and why.

### C5. Design A Unique ID Generator In Distributed Systems

- [ ] W190 Redo: Sum Between Range (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W191 Design A Unique ID Generator In Distributed Systems: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W192 Redo: K-Sum Subarrays (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W193 Design A Unique ID Generator In Distributed Systems: read the chapter and list where it differs from your design and why.

### C6. Design A URL Shortener

- [ ] W194 Redo: Product Array Without Current Element (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W195 Design A URL Shortener: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W196 Redo: Invert Binary Tree (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W197 Design A URL Shortener: read the chapter and list where it differs from your design and why.

### C7. Design A Web Crawler

- [ ] W198 Redo: Balanced Binary Tree Validation (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W199 Design A Web Crawler: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W200 Redo: Rightmost Nodes of a Binary Tree (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W201 Design A Web Crawler: read the chapter and list where it differs from your design and why.

### C8. Design A Notification System

- [ ] W202 Redo: Widest Binary Tree Level (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W203 Design A Notification System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W204 Redo: Binary Search Tree Validation (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W205 Design A Notification System: read the chapter and list where it differs from your design and why.

### C9. Design A News Feed System

- [ ] W206 Redo: Lowest Common Ancestor (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W207 Design A News Feed System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W208 Redo: Build Binary Tree From Preorder and Inorder Traversals (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W209 Design A News Feed System: read the chapter and list where it differs from your design and why.

### C10. Design A Chat System

- [ ] W210 Redo: Maximum Sum of a Continuous Path in a Binary Tree (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W211 Design A Chat System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W212 Redo: Binary Tree Symmetry (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W213 Design A Chat System: read the chapter and list where it differs from your design and why.

### C11. Design A Search Autocomplete System

- [ ] W214 Redo: Binary Tree Columns (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W215 Design A Search Autocomplete System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W216 Redo: Kth Smallest Number in a Binary Search Tree (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W217 Design A Search Autocomplete System: read the chapter and list where it differs from your design and why.

### C12. Design YouTube

- [ ] W218 Redo: Serialize and Deserialize a Binary Tree (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W219 Design YouTube: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W220 Redo: Design a Trie (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W221 Design YouTube: read the chapter and list where it differs from your design and why.

### C13. Design Google Drive

- [ ] W222 Redo: Insert and Search Words with Wildcards (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W223 Design Google Drive: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W224 Redo: Find All Words on a Board (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W225 Design Google Drive: read the chapter and list where it differs from your design and why.

### C14. Proximity Service

- [ ] W226 Redo: Graph Deep Copy (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W227 Proximity Service: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W228 Redo: Count Islands (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W229 Proximity Service: read the chapter and list where it differs from your design and why.

### C15. Nearby Friends

- [ ] W230 Redo: Matrix Infection (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W231 Nearby Friends: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W232 Redo: Bipartite Graph Validation (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W233 Nearby Friends: read the chapter and list where it differs from your design and why.

### C16. Google Maps

- [ ] W234 Redo: Longest Increasing Path (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W235 Google Maps: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W236 Redo: Shortest Transformation Sequence (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W237 Google Maps: read the chapter and list where it differs from your design and why.

### C17. Distributed Message Queue

- [ ] W238 Redo: Merging Communities (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W239 Distributed Message Queue: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W240 Redo: Prerequisites (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W241 Distributed Message Queue: read the chapter and list where it differs from your design and why.

### C18. Metrics Monitoring and Alerting System

- [ ] W242 Redo: Shortest Path (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W243 Metrics Monitoring and Alerting System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W244 Redo: Connect the Dots (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W245 Metrics Monitoring and Alerting System: read the chapter and list where it differs from your design and why.

### C19. Ad Click Event Aggregation

- [ ] W246 Redo: Find All Permutations (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W247 Ad Click Event Aggregation: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W248 Redo: Find All Subsets (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W249 Ad Click Event Aggregation: read the chapter and list where it differs from your design and why.

### C20. Hotel Reservation System

- [ ] W250 Redo: N Queens (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W251 Hotel Reservation System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W252 Redo: Combinations of a Sum (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W253 Hotel Reservation System: read the chapter and list where it differs from your design and why.

### C21. Distributed Email Service

- [ ] W254 Redo: Phone Keypad Combinations (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W255 Distributed Email Service: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W256 Redo: Climbing Stairs (Easy), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W257 Distributed Email Service: read the chapter and list where it differs from your design and why.

### C22. S3-like Object Storage

- [ ] W258 Redo: Minimum Coin Combination (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W259 S3-like Object Storage: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W260 Redo: Matrix Pathways (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W261 S3-like Object Storage: read the chapter and list where it differs from your design and why.

### C23. Real-time Gaming Leaderboard

- [ ] W262 Redo: Neighborhood Burglary (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W263 Real-time Gaming Leaderboard: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W264 Redo: Longest Common Subsequence (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W265 Real-time Gaming Leaderboard: read the chapter and list where it differs from your design and why.

### C24. Payment System

- [ ] W266 Redo: Longest Palindrome in a String (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W267 Payment System: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W268 Redo: Maximum Subarray Sum (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W269 Payment System: read the chapter and list where it differs from your design and why.

### C25. Digital Wallet

- [ ] W270 Redo: 0/1 Knapsack (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W271 Digital Wallet: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W272 Redo: Largest Square in a Matrix (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W273 Digital Wallet: read the chapter and list where it differs from your design and why.

### C26. Stock Exchange

- [ ] W274 Redo: Jump to the End (Medium), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W275 Stock Exchange: without reading the chapter, work the design in 45 minutes: requirements, estimates, diagram, the two hardest trade-offs.
- [ ] W276 Redo: Gas Stations (Hard), cold, against a 30-minute timer. Note what slowed you down.
- [ ] W277 Stock Exchange: read the chapter and list where it differs from your design and why.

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

## Learning and blog, stage B: object-oriented design patterns

Each pattern is chosen after the practice design it follows, from what that design actually leaned on.

- [ ] L061 Topic: sealed hierarchies. Write a `switch` on type that silently misses a newly added type, pinned by a test; then a sealed hierarchy so the compiler catches it.

### B2. After Design a Parking Lot

- [ ] L062 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L063 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B3. After Design a Movie Ticket Booking System

- [ ] L064 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L065 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B4. After Design a Unix File Search System

- [ ] L066 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L067 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B5. After Design a Vending Machine

- [ ] L068 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L069 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B6. After Design an Elevator System

- [ ] L070 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L071 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B7. After Design a Grocery Store System

- [ ] L072 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L073 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B8. After Design a Tic Tac Toe Game

- [ ] L074 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L075 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B9. After Design a Blackjack Game

- [ ] L076 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L077 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B10. After Design a Shipping Locker System

- [ ] L078 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L079 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B11. After Design an ATM System

- [ ] L080 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L081 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### B12. After Design a Restaurant Management System

- [ ] L082 Topic: the design pattern this design leaned on (1 of 2). Write the version that fails without it, in `design-patterns/`.
- [ ] L083 Topic (2 of 2). Apply the pattern, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

## Learning and blog, stage C: system design components

The component named for each chapter is a suggestion to confirm once the chapter has been read.

### C2. After Design A Rate Limiter

- [ ] L084 Topic: token bucket and sliding-window counters (1 of 2). Write the version that fails.
- [ ] L085 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C3. After Design Consistent Hashing

- [ ] L086 Topic: a hash ring with virtual nodes (1 of 2). Write the version that fails.
- [ ] L087 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C4. After Design A Key-value Store

- [ ] L088 Topic: quorum reads and writes with vector clocks (1 of 2). Write the version that fails.
- [ ] L089 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C5. After Design A Unique ID Generator In Distributed Systems

- [ ] L090 Topic: a Snowflake-style identifier (1 of 2). Write the version that fails.
- [ ] L091 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C6. After Design A URL Shortener

- [ ] L092 Topic: base-62 encoding and collision handling (1 of 2). Write the version that fails.
- [ ] L093 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C7. After Design A Web Crawler

- [ ] L094 Topic: a bloom filter for seen URLs (1 of 2). Write the version that fails.
- [ ] L095 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C8. After Design A Notification System

- [ ] L096 Topic: retry with backoff and de-duplication (1 of 2). Write the version that fails.
- [ ] L097 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C9. After Design A News Feed System

- [ ] L098 Topic: fan-out on write against fan-out on read (1 of 2). Write the version that fails.
- [ ] L099 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C10. After Design A Chat System

- [ ] L100 Topic: message ordering and delivery acknowledgements (1 of 2). Write the version that fails.
- [ ] L101 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C11. After Design A Search Autocomplete System

- [ ] L102 Topic: a trie with top-k cached per node (1 of 2). Write the version that fails.
- [ ] L103 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C12. After Design YouTube

- [ ] L104 Topic: chunked upload and resumable transfer (1 of 2). Write the version that fails.
- [ ] L105 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C13. After Design Google Drive

- [ ] L106 Topic: block-level delta sync (1 of 2). Write the version that fails.
- [ ] L107 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C14. After Proximity Service

- [ ] L108 Topic: geohash and quadtree (1 of 2). Write the version that fails.
- [ ] L109 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C15. After Nearby Friends

- [ ] L110 Topic: publish and subscribe channels (1 of 2). Write the version that fails.
- [ ] L111 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C16. After Google Maps

- [ ] L112 Topic: A* over a road graph (1 of 2). Write the version that fails.
- [ ] L113 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C17. After Distributed Message Queue

- [ ] L114 Topic: an append-only log with offsets (1 of 2). Write the version that fails.
- [ ] L115 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C18. After Metrics Monitoring and Alerting System

- [ ] L116 Topic: time-series storage and downsampling (1 of 2). Write the version that fails.
- [ ] L117 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C19. After Ad Click Event Aggregation

- [ ] L118 Topic: windowed stream aggregation (1 of 2). Write the version that fails.
- [ ] L119 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C20. After Hotel Reservation System

- [ ] L120 Topic: optimistic locking against double booking (1 of 2). Write the version that fails.
- [ ] L121 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C21. After Distributed Email Service

- [ ] L122 Topic: an inverted index for mail search (1 of 2). Write the version that fails.
- [ ] L123 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C22. After S3-like Object Storage

- [ ] L124 Topic: erasure coding against replication (1 of 2). Write the version that fails.
- [ ] L125 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C23. After Real-time Gaming Leaderboard

- [ ] L126 Topic: a skip list as a sorted set (1 of 2). Write the version that fails.
- [ ] L127 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C24. After Payment System

- [ ] L128 Topic: idempotency keys and a double-entry ledger (1 of 2). Write the version that fails.
- [ ] L129 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C25. After Digital Wallet

- [ ] L130 Topic: sagas against two-phase commit (1 of 2). Write the version that fails.
- [ ] L131 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.

### C26. After Stock Exchange

- [ ] L132 Topic: an order book and matching engine (1 of 2). Write the version that fails.
- [ ] L133 Topic (2 of 2). The real one, with tests. Read Claude's article draft against your `NOTES.md`, correct it, and publish if the gates pass.
