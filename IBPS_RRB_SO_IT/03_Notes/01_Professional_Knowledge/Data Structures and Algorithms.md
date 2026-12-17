---
title: Data Structures and Algorithms
syllabus_refs: [P1-1.5]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources:
  - https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/
  - https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus
  - https://thevictorykey.com/rrb-so-it/professional-knowledge-questions
  - https://www.bankersadda.com/ibps-so-previous-year-question-paper/
priority: high
---

# Data Structures and Algorithms

> [!exam-focus]
> **Weightage & Trend**: Expect **4–7 questions** covering Asymptotic Time/Space Complexity, Sorting & Searching comparisons, Stack expression conversion/evaluation, Tree Traversals/AVL height bounds, Hashing Load Factor, and Graph MST/Shortest-Path algorithms (estimate derived from IBPS SO IT 2024–2025 & RRB SO IT 2016/2024 recall analyses; 2024 and 2025 papers alone tested Quick Sort tail-recursion space, Radix Sort, Selection Sort swap counts, BST Inorder, Postfix evaluation, AVL height, and Kruskal's MST).
> **Question Styles**: Complexity classification across Best/Avg/Worst cases, sorting stability/swap/comparison traits, expression evaluation (max stack depth or postfix output), AVL tree minimum-node height bounds, and distinguishing MST vs Shortest-Path algorithms.
> **Typical Traps**: Thinking `Build-Heap` takes $O(n \log n)$ instead of **$O(n)$**; forgetting Quick Sort worst-case space is $O(n)$ without tail-call optimization on the larger partition ($O(\log n)$ average/tail-recursive); confusing **Dijkstra** (fails negative edges) with **Bellman-Ford** (handles negative edges, detects cycles, NOT MST); mistaking **Selection Sort** ($O(n)$ swaps) for Bubble/Insertion Sort ($O(n^2)$ swaps).

## Core explanation

### 1. Asymptotic Complexity & Master Theorem

- **$O(g(n))$ (Big-O)**: Asymptotic **upper bound** ($f(n) \le c \cdot g(n)$ for $n \ge n_0$); typically used for worst-case complexity.
- **$\Omega(g(n))$ (Big-Omega)**: Asymptotic **lower bound** ($f(n) \ge c \cdot g(n)$).
- **$\Theta(g(n))$ (Big-Theta)**: **Tight bound** ($f(n) = O(g(n))$ and $f(n) = \Omega(g(n))$).
- **Standard Growth Hierarchy**:
  $$O(1) < O(\log \log n) < O(\log n) < O(\sqrt{n}) < O(n) < O(n \log n) < O(n^2) < O(n^3) < O(2^n) < O(n!)$$

**Master Theorem** for divide-and-conquer recurrences $T(n) = a\,T(n/b) + f(n)$ where $a \ge 1, b > 1$ (compare $f(n)$ against watershed $n^{\log_b a}$):
1. **Case 1 (Leaves dominate)**: If $f(n) = O(n^{\log_b a - \epsilon})$ for some $\epsilon > 0 \implies T(n) = \Theta(n^{\log_b a})$.
2. **Case 2 (Balanced)**: If $f(n) = \Theta(n^{\log_b a} \log^k n)$ ($k \ge 0$) $\implies T(n) = \Theta(n^{\log_b a} \log^{k+1} n)$.
3. **Case 3 (Root dominates)**: If $f(n) = \Omega(n^{\log_b a + \epsilon})$ and regularity $a\,f(n/b) \le c\,f(n)$ holds $\implies T(n) = \Theta(f(n))$.

| Recurrence | Example Algorithm | Result |
|---|---|---|
| $T(n) = T(n/2) + O(1)$ | **Binary Search** | $\Theta(\log n)$ |
| $T(n) = 2T(n/2) + O(n)$ | **Merge Sort / Avg Quick Sort** | $\Theta(n \log n)$ |
| $T(n) = T(n-1) + O(n)$ | **Worst-case Quick Sort / Selection Sort** | $\Theta(n^2)$ |
| $T(n) = 2T(n-1) + O(1)$ | **Tower of Hanoi / Naive Fibonacci** | $\Theta(2^n)$ |

### 2. Linear Data Structures: Arrays, Linked Lists, Stacks & Queues

- **Arrays & Address Calculation**: Contiguous memory giving **$O(1)$ random access**, **$O(n)$ arbitrary insert/delete**.
  For 2D array `A[M][N]` starting at base `B` with element size `W` (0-indexed):
  - **Row-Major**: $\text{Addr}(A[i][j]) = B + W \cdot (i \cdot N + j)$
  - **Column-Major**: $\text{Addr}(A[i][j]) = B + W \cdot (j \cdot M + i)$
  - **Sparse Matrices**: Stored efficiently via **3-Tuple `(Row, Col, Value)`** or **CSR (Compressed Sparse Row)** format when most entries are zero.
- **Linked Lists**: Non-contiguous nodes linked by pointers; **$O(n)$ access/search**, **$O(1)$ insert/delete** given the predecessor/node pointer.
  - **Singly** (`data + next`), **Doubly** (`prev + data + next` — bidirectional traversal & $O(1)$ node deletion), **Circular** (`last.next = head` — ideal for Round-Robin CPU scheduling).
- **Stacks (LIFO)**: `push()`, `pop()`, `peek()` all **$O(1)$**. Applications: Function call stack, **UNDO/REDO** editors, DFS, Balanced parentheses, **Infix $\leftrightarrow$ Postfix / Prefix** conversion and evaluation.
  - **Infix $\to$ Postfix Operator Precedence**: `()` $\to$ `^` (Right-associative) $\to$ `* / %` (Left-associative) $\to$ `+ -` (Left-associative).
  - *Example Trace*: `(a + b) * (c - d)` $\to$ `ab+` $\cdot$ `cd-` $\to$ **`ab+cd-*`**.
  - *Postfix Evaluation Stack Rule*: Scan left-to-right; push operands; on binary operator `op`, pop `B` (top) then `A` (next), push `A op B`.
- **Queues (FIFO)**: `enqueue()` at `rear`, `dequeue()` at `front` in **$O(1)$**.
  - **Circular Queue** of capacity `N`: Eliminates false overflow in arrays; **Empty** when `front == -1`; **Full** when `(rear + 1) % N == front`.
  - **Deque**: Double-ended queue allowing $O(1)$ insert/delete at both ends. **Priority Queue**: Serves highest-priority element first (typically implemented with a Binary Heap).

### 3. Trees, BST, AVL Trees, B/B+ Trees & Heaps

#### Binary Tree Formulas (Root at Level `0`, Height `h`)
- Max nodes at level $i$: **$2^i$**.
- Max nodes in binary tree of height $h$: **$2^{h+1} - 1$** *(or $2^h - 1$ if height is defined by node count)*.
- Min height for $n$ nodes: **$\lfloor \log_2 n \rfloor$** (root height `0`); max height (skewed) $= n - 1$.
- **Leaf-to-Degree-2 Theorem**: In any non-empty binary tree, **$n_0 = n_2 + 1$** (leaves = internal nodes with 2 children + 1). Total edges $= n - 1$.
- **Full / Strict Binary Tree**: Every internal node has 0 or 2 children. **Complete Binary Tree**: All levels filled except possibly the last, which fills **left-to-right** (used for array-backed Heaps).

#### Tree Traversals & Unique Reconstruction
- **Preorder (NLR)**: Root, Left, Right (prefix notation / tree cloning).
- **Inorder (LNR)**: Left, Root, Right — **outputs elements of a Binary Search Tree (BST) in sorted ascending order!**
- **Postorder (LRN)**: Left, Right, Root (postfix notation / directory deletion / memory freeing).
- **Level-Order (BFS)**: Uses a **Queue** layer-by-layer.
- **Reconstruction Rule**: A binary tree is uniquely determined iff **Inorder** plus **either Preorder or Postorder** is given. *(Preorder + Postorder alone is ambiguous unless the tree is strictly full).*

#### Balanced Trees & Binary Heaps
- **BST**: Search/Insert/Delete $= O(h)$ ($O(\log n)$ balanced, **$O(n)$ worst-case** when skewed by sorted input).
- **AVL Tree**: Self-balancing BST enforcing **Balance Factor** $BF = h_L - h_R \in \{-1, 0, +1\}$ at every node. All operations are **$O(\log n)$ worst-case**.
  - **Minimum nodes in AVL tree of height $h$ (root height `0`)**: Fibonacci recurrence **$N(h) = 1 + N(h-1) + N(h-2)$** with $N(0)=1, N(1)=2 \implies N(2)=4, N(3)=7, N(4)=12, N(5)=20$. *(Thus an AVL tree with 12 nodes can reach a maximum height of **4** when root is at level 0!)*

```mermaid
flowchart TD
  IMB["AVL Node Unbalanced (|BF| == 2)"] --> LCASE{"Left-Heavy (+2)?"}
  IMB --> RCASE{"Right-Heavy (-2)?"}
  LCASE -->|"Inserted in Left-Left"| LL["LL: Single Right Rotation"]
  LCASE -->|"Inserted in Left-Right"| LR["LR: Left Rotation on Child, then Right Rotation"]
  RCASE -->|"Inserted in Right-Right"| RR["RR: Single Left Rotation"]
  RCASE -->|"Inserted in Right-Left"| RL["RL: Right Rotation on Child, then Left Rotation"]
```

The AVL rebalancing flowchart classifies the four rotation cases triggered whenever an insertion or deletion breaks the $\{-1, 0, +1\}$ balance-factor invariant. Outer-branch imbalances (**LL** and **RR**) are restored with a **single** opposite-direction rotation, whereas inner zig-zag imbalances (**LR** and **RL**) first align the child subtree with an inner rotation before rotating the unbalanced ancestor to restore logarithmic height.

- **B-Tree & B+ Tree**: Multi-way balanced search trees optimizing disk block I/O. In a **B-Tree** of order $m$, each internal node has $\lceil m/2 \rceil$ to $m$ children. In a **B+ Tree**, all data records/pointers sit at leaf level linked sequentially, supporting fast range scans (see [[DBMS and SQL Fundamentals]]).
- **Binary Heap (0-indexed Array)**: Complete binary tree where `parent(i) = (i - 1) // 2`, `left(i) = 2i + 1`, `right(i) = 2i + 2`.
  - `Peek-Max/Min`: **$O(1)$** | `Insert`: **$O(\log n)$** | `Extract-Max/Min`: **$O(\log n)$** | **`Build-Heap` (bottom-up Floyd's algorithm): $O(n)$** *(NOT $O(n \log n)$!)*.

### 4. Graphs, Shortest Paths & Minimum Spanning Trees (MST)

- **Representations**: **Adjacency Matrix** takes **$O(V^2)$ space** and checks edge $(u,v)$ in **$O(1)$**; **Adjacency List** takes **$O(V + E)$ space** and is optimal for sparse graphs.
- **Traversals**:
  - **BFS (Breadth-First Search)**: Uses a **Queue**, $O(V + E)$ time; finds **shortest path in unweighted graphs**.
  - **DFS (Depth-First Search)**: Uses a **Stack / Recursion**, $O(V + E)$ time; detects cycles, finds connected/strongly connected components, and produces **Topological Sort** on **DAGs** (Directed Acyclic Graphs — also computable via Kahn's in-degree Queue algorithm).

| Graph Algorithm | Problem Solved | Strategy | Handles Negative Weights? | Time Complexity | Key Exam Fact |
|---|---|---|---|---|---|
| **Dijkstra's** | Single-Source Shortest Path | Greedy (Min-Heap) | **No** (fails with negative edges) | $O((V + E)\log V)$ | Fails if negative edge lowers a settled distance |
| **Bellman-Ford** | Single-Source Shortest Path | Dynamic Programming (relaxes all $E$ edges $V-1$ times) | **Yes** (detects negative cycles on $V$-th pass) | $O(V \cdot E)$ | **NOT** an MST algorithm! |
| **Floyd-Warshall** | **All-Pairs** Shortest Path | Dynamic Programming | **Yes** (no negative cycles) | $O(V^3)$ | Matrix DP over intermediate vertices |
| **Prim's** | **Minimum Spanning Tree** | Greedy (grows 1 tree from start vertex via Min-Heap) | Yes (MST works on any real weights) | $O(E \log V)$ | Preferred for **dense** graphs |
| **Kruskal's** | **Minimum Spanning Tree** | Greedy (**sorts edges by weight**, adds smallest edge not forming cycle via **Union-Find DSU**) | Yes | $O(E \log E)$ | Preferred for **sparse** graphs; every spanning tree of $V$ vertices has **$V - 1$ edges** |

### 5. Searching, Sorting Master Table, Hashing & Algorithm Paradigms

- **Linear Search**: Unsorted data, $O(n)$ worst/avg. **Binary Search**: Requires **sorted random-access array**, $O(\log n)$ time, $O(1)$ iterative space ($O(\log n)$ recursive stack). **Interpolation Search**: $O(\log \log n)$ avg on uniformly distributed sorted keys, $O(n)$ worst.

#### Comprehensive Sorting Algorithms Cheat Table

| Algorithm | Best Time | Average Time | Worst Time | Aux Space | In-Place? | Stable? | Core Exam Trait |
|---|---|---|---|---|---|---|---|
| **Bubble Sort** | $O(n)$ *(flag opt)* | $O(n^2)$ | $O(n^2)$ | $O(1)$ | Yes | **Yes** | Adjacent comparisons; max swaps $O(n^2)$ |
| **Selection Sort** | $O(n^2)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ | Yes | No | **Minimum swaps in worst case: $O(n)$ (at most $n-1$ swaps)** |
| **Insertion Sort** | **$O(n)$** | $O(n^2)$ | $O(n^2)$ | $O(1)$ | Yes | **Yes** | **Best choice for small or nearly sorted arrays** (low overhead, adaptive) |
| **Merge Sort** | $\Theta(n \log n)$ | $\Theta(n \log n)$ | **$\Theta(n \log n)$** | **$O(n)$** *(array)* | No | **Yes** | **Divide & Conquer; identical best/avg/worst complexity; best for Linked Lists** |
| **Quick Sort** | $O(n \log n)$ | $O(n \log n)$ | **$O(n^2)$** *(already sorted + bad pivot)* | **$O(\log n)$ avg** *(tail-recursive)* / $O(n)$ worst | Yes | No | Fastest average in-memory sort; **randomized pivot** avoids worst case |
| **Heap Sort** | $O(n \log n)$ | $O(n \log n)$ | **$O(n \log n)$** | **$O(1)$** | Yes | No | Combines $O(n \log n)$ worst-case guarantee with $O(1)$ space |
| **Counting Sort** | $O(n + k)$ | $O(n + k)$ | $O(n + k)$ | $O(n + k)$ | No | **Yes** | **Non-comparison**; integer keys in small range $0..k$ |
| **Radix Sort** | $O(d(n+k))$ | $O(d(n+k))$ | $O(d(n+k))$ | $O(n + k)$ | No | **Yes** | **Non-comparison** digit-by-digit sort (requires stable inner sort like Counting Sort) |

*(Note: Any comparison-based sort requires $\Omega(n \log n)$ comparisons in the worst case.)*

#### Hashing & Collision Resolution
- **Load Factor ($\alpha$)**: $\alpha = \frac{n}{m}$ = **(Number of stored elements) / (Total table slots)**.
- **Separate Chaining**: Each bucket holds a linked list (or balanced tree); allows $\alpha > 1$; average search $O(1 + \alpha)$.
- **Open Addressing** (requires $\alpha \le 1$, all keys stored directly inside table slots):
  - **Linear Probing**: $h_i(k) = (h(k) + i) \bmod m \implies$ suffers **Primary Clustering** (long contiguous occupied blocks).
  - **Quadratic Probing**: $h_i(k) = (h(k) + c_1 i + c_2 i^2) \bmod m \implies$ eliminates primary clustering, suffers **Secondary Clustering**.
  - **Double Hashing**: $h_i(k) = (h_1(k) + i \cdot h_2(k)) \bmod m \implies$ best open-addressing distribution (avoiding both clustering types; $h_2(k)$ must never be 0).

#### Algorithm Design Paradigms & DP
- **Divide & Conquer**: Break into independent subproblems, solve recursively, combine (Merge Sort, Quick Sort, Binary Search, Strassen's Matrix Multiplication $O(n^{2.81})$).
- **Greedy**: Make locally optimal choice at each step (Kruskal's, Prim's, Dijkstra's, Huffman Coding, Fractional Knapsack — *fails* for 0/1 Knapsack).
- **Dynamic Programming (DP)**: Applies when **Optimal Substructure** and **Overlapping Subproblems** both hold.
  - **Memoization (Top-Down)**: Recursive + lookup table caching intermediate results of repeated subproblems.
  - **Tabulation (Bottom-Up)**: Iterative DP table filling.
  - *Exam Benchmarks*: **0/1 Knapsack** $O(nW)$; **LCS** $O(mn)$; **Longest Increasing Subsequence (LIS)** classical nested-loop DP $= O(n^2)$ (binary-search optimization $= O(n \log n)$).

```mermaid
flowchart TD
  PR{"Problem Type"} -->|"Shortest Path"| SP{"Negative Edges?"}
  SP -->|"No"| DIJ["Dijkstra: O((V+E) log V)"]
  SP -->|"Yes"| BF["Bellman-Ford: O(VE)"]
  PR -->|"Min Spanning Tree"| MST{"Graph Density?"}
  MST -->|"Sparse"| KRU["Kruskal: Sort Edges + Union-Find"]
  MST -->|"Dense"| PRI["Prim: Grow Vertex Tree + Min-Heap"]
  PR -->|"Sorting"| SRT{"Constraint?"}
  SRT -->|"Worst O(n log n) + Stable"| MRG["Merge Sort (O(n) Space)"]
  SRT -->|"Nearly Sorted / Small"| INS["Insertion Sort (O(n) Best)"]
  SRT -->|"Fixed-Width Digits"| RAD["Radix Sort (Non-Comparison)"]
```

The algorithm selection decision map connects common IBPS exam constraints directly to the optimal textbook algorithm. For shortest paths, **negative edge weights** dictate choosing **Bellman-Ford** over **Dijkstra**, whereas Minimum Spanning Trees split between **Kruskal's** edge-sorting approach on sparse graphs and **Prim's** heap-driven growth on dense graphs. For sorting, strict stability and guaranteed $O(n \log n)$ bounds point to **Merge Sort**, nearly sorted small inputs favor **Insertion Sort**, and fixed-digit keys bypass the comparison lower bound using **Radix Sort**.

## Mnemonics

- **Tree Traversals (Position of `N` = Node/Root)**: **Pre**order = **`N`** first (`NLR`); **In**order = **`N`** in middle (`LNR` — **S**orted in B**S**T); **Post**order = **`N`** last (`LRN`).
- **Sorting Stability ("Can BIMS Count Radishes?")**: Stable sorts = **B**ubble, **I**nsertion, **M**erge, **C**ounting, **R**adix. Unstable = **Q**uick, **H**eap, **S**election.
- **Dijkstra vs Bellman-Ford**: **D**ijkstra **D**islikes negative edges (Greedy); **B**ellman-Ford **B**raves negative edges (DP).
- **AVL Rotations**: **Single** turn for outer legs (**LL** $\to$ Right, **RR** $\to$ Left); **Double** turn for elbows (**LR**, **RL**).
- **Heap Build**: `Build-Heap` = **$O(n)$** (Linear!), `Heap-Sort` = **$O(n \log n)$**.

## Related notes

- [[Programming in C and OOPs]]
- [[DBMS and SQL Fundamentals]]
- [[Operating Systems and Linux]]
- [[Computer Organization and Compiler Design]]
- [[Software Engineering and Testing]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (IBPS SO IT Mains 2025, 09 Nov 2025 — `IBPS_SO_IT_Mains_2025_Adda.pdf` Q27, Q28, Q29, Q30, Q31; hub: https://www.bankersadda.com/ibps-so-previous-year-question-paper/)**:
  - Q27: *"Which algorithm finds the Minimum Spanning Tree by selecting edges in increasing order of weight?"* $\to$ **Answer: (c) Kruskal's Algorithm**.
  - Q28: *"In which case is Insertion Sort better than Quick Sort and Merge Sort?"* $\to$ **Answer: (c) Small, nearly sorted, uses less memory**.
  - Q29: *"Which of the following sorting algorithms does not use comparison operations?"* $\to$ **Answer: (c) Radix Sort**.
  - Q31: *"What is the space complexity of a tail-recursive implementation of Quick Sort on an array of size n?"* $\to$ **Answer: (c) $O(\log n)$** *(average/best-case stack depth with tail recursion optimization; worst case remains $O(n)$ unless recursing only on smaller half)*.
- **PYQ (IBPS SO IT Mains 2024, 14 Dec 2024 — `IBPS_SO_IT_Mains_2024_Adda.pdf` Q3, Q29, Q30, Q40, Q42, Q45, Q50)**:
  - Q3: *"What is the time complexity of the classical Dynamic Programming approach using nested loops for the LIS problem?"* $\to$ **Answer: (c) $O(n^2)$**.
  - Q29: Postfix expression for `(a+b)*(c-d)` $\to$ **`ab+cd-*`** **Answer: (a)**.
  - Q30: Load factor in a hash table $\to$ **Ratio of stored elements to the total number of slots** **Answer: (b)**.
  - Q40: Sorting algorithm with identical best, average, and worst-case time complexity $\to$ **Merge Sort** **Answer: (a)**.
  - Q42: Inorder traversal of BST inserting `46, 72, 39, 58, 21, 13, 65, 87, 99` $\to$ **Sorted order `13, 21, 39, 46, 58, 65, 72, 87, 99`** **Answer: (b)**.
  - Q45: In-place comparison sort performing **minimum swaps in the worst case** $\to$ **Selection Sort** **Answer: (c)**.
  - Q50: Primary purpose of **memoization** in DP $\to$ **Store intermediate results of repeated subproblems** **Answer: (b)**.
- **PYQ (IBPS SO IT Mains 2023 & 2022 — `IBPS_SO_IT_Mains_2023_Adda.pdf` Q11, Q56, Q57; `IBPS_SO_IT_Mains_2022_Adda.pdf` Q40)**:
  - 2023 Q56: *"What is the maximum number of elements present simultaneously in the operand stack while evaluating the postfix expression: `6 2 3 + - 3 8 2 / + *`"* $\to$ **Answer: (d) 4** *(stack reaches `[1, 3, 8, 2]` right before `/`)*.
  - 2023 Q57: Not an MST algorithm $\to$ **Bellman-Ford Algorithm** **Answer: (d)**.
  - 2022 Q40: *"What is the height of an AVL tree with 12 nodes, assuming the degree of the root node is 0?"* $\to$ **Answer: (b) 4** *(note: max height via Fibonacci bound $N(4) = 12$ with root level `0`)*.
- **Expected (inspired by https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/ & https://thevictorykey.com/rrb-so-it/professional-knowledge-questions)**:
  *Q: A binary tree has 15 internal nodes with exactly 2 children each and 10 internal nodes with exactly 1 child each. How many leaf nodes does the tree contain?*
  (a) 15 (b) 16 (c) 25 (d) 26 (e) 31.
  **Answer: (b) 16**. By $n_0 = n_2 + 1$, leaf count depends solely on degree-2 nodes: $15 + 1 = 16$ (degree-1 nodes do not increase leaf count).
- **Expected (inspired by https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus)**:
  *Q: What is the asymptotic tight time complexity of solving the recurrence $T(n) = 4T(n/2) + n^2$ using the Master Theorem?*
  (a) $\Theta(n)$ (b) $\Theta(n^2)$ (c) $\Theta(n^2 \log n)$ (d) $\Theta(n^3)$ (e) $\Theta(2^n)$.
  **Answer: (c) $\Theta(n^2 \log n)$**. Here $a=4, b=2 \implies n^{\log_2 4} = n^2$, matching $f(n) = \Theta(n^2)$ (Master Theorem Case 2 with $k=0$).

> [!summary] Quick revision
> - **Master Theorem**: Compare $f(n)$ vs $n^{\log_b a}$; Binary Search $= O(\log n)$; Merge Sort $= \Theta(n \log n)$ always.
> - **Trees**: Leaf formula **$n_0 = n_2 + 1$**; BST **Inorder** = sorted ascending; **AVL** max height for 12 nodes (root `0`) $= 4$ ($N(h) = 1 + N(h-1) + N(h-2)$); `Build-Heap` $= O(n)$.
> - **Sorting**: **Insertion** best on small/nearly-sorted ($O(n)$ best); **Selection** min worst-case swaps ($O(n)$); **Merge** identical $\Theta(n \log n)$ + stable; **Quick** $O(\log n)$ tail-recursive space / $O(n^2)$ worst; **Radix/Counting** non-comparison.
> - **Hashing**: Load factor $\alpha = n / m$; **Double Hashing** avoids primary & secondary clustering.
> - **Graphs**: **BFS** (Queue, unweighted shortest path); **DFS** (Stack, Topological Sort on DAG); **Dijkstra** fails on negative weights; **Bellman-Ford** $O(VE)$ detects negative cycles; **Prim's & Kruskal's** find MST ($V-1$ edges).
> - **DP**: Optimal Substructure + Overlapping Subproblems; **Memoization** caches repeated subproblems top-down; Classical **LIS DP** $= O(n^2)$.
