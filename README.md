# DSA in Python

A structured collection of **Data Structures and Algorithms (DSA)** implementations and LeetCode problem solutions written in **Python**.

This repository tracks consistent, topic-by-topic DSA practice—covering core data structures, problem-solving patterns, classic sorting algorithms, daily challenges, and live LeetCode contests.

---

## Repository Snapshot

| Metric | Count |
| :--- | :---: |
| **Total Python Files** | **384** |
| **LeetCode Problem Files** | **378** |
| **Sorting Algorithm Implementations** | **6** |
| **Top-Level Categories** | **25** |
| **Contest Rounds Logged** | **14** (9 Weekly, 5 Biweekly) |

> **Progress Note:** Since starting on August 20, 2026, this repository has grown to **378 problem solution files** (with a few cross-topic problems revisited across multiple categories) alongside **6 foundational sorting algorithm implementations**.

---

## Repository Structure

### Core Arrays & Strings (57 files)

| Category | Files | Focus Areas |
| :--- | :---: | :--- |
| [`Array_I/`](./Array_I) | 3 | Foundational array construction and linear scans |
| [`Array_II/`](./Array_II) | 3 | Index mapping and frequency/set logic |
| [`Array_Problems/`](./Array_Problems) | 35 | Array manipulation, in-place updates, sorting & greedy basics |
| [`2D_Array/`](./2D_Array) | 6 | Matrix traversal, diagonals, Pascal's triangle |
| [`String/`](./String) | 10 | String parsing, character counting, reversals, matching |

### Algorithmic Patterns & Techniques (109 files)

| Category | Files | Focus Areas |
| :--- | :---: | :--- |
| [`Two_Pointers/`](./Two_Pointers) | 14 | Opposite-end & same-direction pointers, in-place filtering |
| [`Sliding_Window/`](./Sliding_Window) | 5 | Fixed and variable-size subarray/substring windows |
| [`Prefix_Sum_Problem/`](./Prefix_Sum_Problem) | 14 | Running sums, range queries, balance & partition checks |
| [`Searching_Problem/`](./Searching_Problem) | 29 | Binary search, rotated arrays, binary search on answer |
| [`Sorting_Problem/`](./Sorting_Problem) | 1 | Sorting-based transformations |
| [`sorting_algorithm/`](./sorting_algorithm) | 6 | Bubble, Counting, Insertion, Merge, Quick, and Selection Sort |
| [`Interval_Problem/`](./Interval_Problem) | 5 | Interval merging, insertion, and greedy overlap removal |
| [`Maths_Problem/`](./Maths_Problem) | 18 | Digit operations, parity, primes, GCD, bit manipulation |
| [`Recursion_Problem/`](./Recursion_Problem) | 5 | Recursive decomposition and mathematical recurrence |
| [`Backtracking_Problem/`](./Backtracking_Problem) | 12 | Subsets, permutations, combinations, N-Queens, Sudoku Solver |

### Data Structures (142 files)

| Category | Files | Focus Areas |
| :--- | :---: | :--- |
| [`Hash_Table_Problem/`](./Hash_Table_Problem) | 53 | Hash maps, sets, frequency counting, pattern mapping |
| [`Linked_List/`](./Linked_List) | 14 | Pointer manipulation, cycle detection, fast/slow pointers, merging |
| [`Stack_Problem/`](./Stack_Problem) | 19 | Monotonic stacks, balanced parentheses, expression evaluation |
| [`Queue_Problem/`](./Queue_Problem) | 6 | FIFO simulation, circular queues, monotonic/card simulation |
| [`Heap_Problem/`](./Heap_Problem) | 20 | Priority queues (`heapq`), Top-K problems, two-heap median |
| [`Binary_Tree_Problem/`](./Binary_Tree_Problem) | 26 | DFS/BFS traversals, tree views, LCA, path sums, pruning |
| [`Binary_Search_Tree_Problem/`](./Binary_Search_Tree_Problem) | 4 | BST search, insertion, deletion, and validation |

### Daily Practice & Contests (76 files)

| Category | Files | Details |
| :--- | :---: | :--- |
| [`Daily_Problem/`](./Daily_Problem) | 51 | Daily challenges and mixed-topic practice (arrays, trees, DP, Union-Find, etc.) |
| [`Weekly_Contest/`](./Weekly_Contest) | 15 | Solutions across 9 rounds (`Weekly_Contest_520`, `522`, `523`, `525`–`530`) |
| [`Biweekly_Contest/`](./Biweekly_Contest) | 10 | Solutions across 5 rounds (`Biweekly_Contest_193`–`197`) |

---

## Learning Roadmap

### Basics
- [x] Arrays & 2D Arrays
- [x] Strings
- [x] Hashing
- [x] Two Pointers
- [x] Sliding Window
- [x] Prefix Sum
- [x] Binary Search
- [x] Recursion
- [x] Sorting Algorithms

### Data Structures
- [x] Linked List
- [x] Stack
- [x] Queue
- [x] Binary Trees
- [x] Binary Search Trees
- [x] Heap / Priority Queue
- [ ] Graphs *(started via `Daily_Problem` & grids; dedicated topic folder planned)*
- [ ] Trie

### Algorithms
- [x] Searching Algorithms
- [x] Sorting Algorithms
- [x] Recursion & Backtracking
- [x] Intervals
- [ ] Greedy Algorithms *(dedicated topic folder planned)*
- [ ] Graph Algorithms *(BFS/DFS/Shortest Path/Union-Find dedicated folder planned)*
- [ ] Dynamic Programming *(started via `Daily_Problem`; dedicated topic folder planned)*

---

## File & Code Conventions

- **Standard LeetCode Problems:** `<ProblemNumber>.<Problem_Title>.py` (e.g., `125.Valid_Palindrome.py`)
- **Contest & Sequenced Sets:** `Q<Number>.<Problem_Title>.py` (e.g., `Q1.Concatenation_of_Array.py`)
- **Classic Algorithms:** `<algorithm_name>.py` inside [`sorting_algorithm/`](./sorting_algorithm)
- **Execution Format:**
  - Most files define a standalone function matching the problem signature and include sample `print(...)` test cases from LeetCode at the bottom so each file can be run directly.
  - Tree and Linked List problems typically use `class Solution` (with lightweight `TreeNode` / `ListNode` definitions in many files).


---

## Approach for Every Problem

1. Understand the problem statement and constraints.
2. Identify the core pattern or data structure.
3. Implement a clean solution in Python.
4. Verify against LeetCode example inputs and edge cases.
5. Track progress across topic folders and contests consistently.
