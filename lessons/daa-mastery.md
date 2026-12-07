# Algorithms Mastery: Design & Analysis of Algorithms, from Beginner to Expert

> **DAA** = *Design and Analysis of Algorithms*. **Design** = how to invent a good step-by-step method. **Analysis** = how to prove it is correct and measure how fast it is and how much memory it needs.
> A living guide: tick topics as you finish them and add your own notes. Started 3 Dec 2026 · Version 1 · own pace, no deadlines.

---

## 0. How to use this guide

- **Python stays the language.** Every algorithm here is written and traced in Python first. (C++ comes later, when the ideas are solid, because C++ is what most contest and systems code uses.)
- **Work top to bottom, one stage at a time.** Each stage builds on the one before. Do not jump to graphs before you are comfortable with recursion.
- Each stage has three levels:
  - 🟢 **Basics**: you can explain it to a friend using a small example.
  - 🟡 **Working**: you can write it from scratch and use it to solve new problems.
  - 🔴 **Expert**: you can prove why it works, state its time and space, and decide when *not* to use it.
- **How to learn every single algorithm (the 7-step loop):**
  1. Read the idea and say it in plain words.
  2. **Trace it by hand** on a tiny input (4–6 items) on paper.
  3. Write it from scratch in Python, without looking.
  4. State the **time** and **space** and say *why*.
  5. Give a one-line reason it is **correct** (see section 1.4).
  6. Solve **3 different problems** that use it.
  7. **Explain it back** as if to a YouTube viewer. Log the alternatives in `approaches.md`.
- If step 2 or step 7 fails, go back to step 1. That is not slow: that *is* the learning.

### Honest timeline
At 10–12 hours a week on weekdays (your plan):

| Goal | Rough time | What it feels like |
|---|---|---|
| 🟢 Stages 1–3 | about 3 months | you read any LeetCode Medium and say "this is a hash map / sort / binary search problem" |
| 🟡 Stages 4–8 | about 6–9 more months | most Mediums solved on your own; contest Q2 and Q3 reachable |
| 🔴 Stages 9–12 | 1–2+ more years | you read research-style problems, prove things, and teach it |

"Expert" is not a date, it is a habit: hundreds of problems **plus** explaining and proving. Nobody gets there by reading alone.

### Where you are now (honest check)
You already do the *first half of stage 1 and 2* without the names: counting dictionaries (242, 383, 347), sets for "seen before?" (217, 442), greedy (1561, 2405, 1689), two pointers (344). This guide gives those things their names and adds the proofs.

---

## 1. Stage 1: What an algorithm is, and how to measure it 🟢

### 1.1 Definitions
- **Algorithm**: a finite list of clear steps that turns an **input** into the right **output**, and always stops.
- **Correct**: it gives the right output for **every** valid input, including the odd ones (empty list, one item, all the same, very large).
- **Efficient**: it uses few steps (**time**) and little extra memory (**space**) *as the input grows*.
- **Pseudocode**: plain-English steps written before the Python. Your STEP-comment skeletons *are* pseudocode.

### 1.2 Counting steps, not seconds
Seconds depend on the computer. **Steps depend on the algorithm.** We count how the number of steps grows when the input size **n** grows.

```python
def total(nums):              # n = len(nums)
    s = 0                     # 1 step
    for x in nums:            # the loop body runs n times
        s += x                # 1 step each time  -> n steps
    return s                  # 1 step
# about n + 2 steps  ->  we say O(n)
```

### 1.3 Big-O, Ω, Θ: the three words
- **O(g(n))**, "at most": the steps grow **no faster** than g(n) (an upper limit, the *worst-case guarantee*).
- **Ω(g(n))**, "at least": the steps grow **no slower** than g(n) (a lower limit).
- **Θ(g(n))**, "exactly this speed": both O and Ω.

Formal version (for later): `f(n) = O(g(n))` if there are numbers `c` and `n0` so that `f(n) ≤ c · g(n)` for every `n ≥ n0`.

**Two rules that remove all the noise:**
1. **Drop constants:** `2n`, `5n`, `n + 100` are all **O(n)**. (This is why your one loop and Alt 1's two loops in LeetCode 442 are the *same class*.)
2. **Keep only the biggest term:** `n² + n + 7` is **O(n²)**.

Loop shapes:
| Code shape | Steps |
|---|---|
| one loop over n items | O(n) |
| loop **after** loop | n + n = O(n) |
| loop **inside** loop (both up to n) | n × n = O(n²) |
| halve the problem every step (binary search) | O(log n) |
| loop of n, each step does a `sort` of n | O(n · n log n) |

### 1.4 Best, average, worst case
Same algorithm, different inputs. Looking for a number in a list with a loop:
- **best**: it is the first item → 1 step
- **worst**: it is last or missing → n steps
- **average**: about n/2 steps

Unless told otherwise, "the complexity" means **worst case**.

### 1.5 Space complexity
Count the **extra** memory your algorithm creates, *not* the input itself.
- A few variables → **O(1)** space ("constant": does not grow with the input).
- A set/dict/list that can grow with the input → **O(n)** space.

(LeetCode 442: your set version = O(n) time, **O(n) space**. The sign-flip version = O(n) time, **O(1) space**.)

### 1.6 The growth ladder: which one can I afford?
Rough rule: **Python does about 10⁷ simple steps per second**. Read the limit in the problem and pick the speed you need:

| Input size n up to | You need at best | Typical algorithm |
|---|---|---|
| 10 | O(n!) | try every ordering |
| 20 | O(2ⁿ) | try every subset |
| 500 | O(n³) | triple loop, Floyd–Warshall |
| 5,000 | O(n²) | loop in a loop, simple DP |
| 100,000 | O(n log n) | sort, heap, binary search |
| 1,000,000+ | O(n) or O(log n) | one pass, hash map, math |

**This table is the most useful tool in the guide.** When the limit says `n ≤ 10⁵`, an O(n²) idea will time out, so you must look for something smarter.

### 1.7 Your own problems, analysed
| Problem | Your way | Time | Space | Better? |
|---|---|---|---|---|
| 242 Valid Anagram | two counting dicts | O(n) | O(n) | sort both is O(n log n) |
| 49 Group Anagrams | key = sorted letters | O(n · k log k) | O(n · k) | counting key gives O(n · k) |
| 347 Top K Frequent | count, then best-so-far k times | O(n + k · u) | O(u) | `sorted` = O(n log n), **buckets = O(n)** |
| 442 Find Duplicates | seen-once set | O(n) | O(n) | sign-flip = O(n) time, **O(1)** space |

(`u` = number of different values, `k` = how many you pick, in 49 `k` = word length.)

### ✅ Stage 1 explain-back
1. Why is `3n + 10` the same as `n` for Big-O?
2. What is the difference between "O(n) time" and "O(1) space"?
3. Why does a loop *inside* a loop multiply, but a loop *after* a loop add?
4. A problem says `n ≤ 10⁵`. Is an O(n²) idea allowed? Why not?

---

## 2. Stage 2: Recursion and the basic data structures 🟢→🟡

### 2.1 Recursion
A function that calls **itself on a smaller version** of the same problem. Every recursion needs:
1. **Base case**: the smallest problem, answered directly (so it stops).
2. **Recursive case**: shrink the problem, call yourself, combine the result.

```python
def factorial(n):
    if n == 0:                    # base case
        return 1
    return n * factorial(n - 1)   # smaller problem
```
- Python keeps a **call stack**: each call waits for the one below it. A missing base case ends in `RecursionError`.
- Trace `factorial(3)` on paper: `3 * (2 * (1 * 1))`.
- You will see the same idea again in divide & conquer, backtracking, trees and DP.

### 2.2 The toolbox (learn what each one *costs*)
| Structure | Good at | Costs (average) | Python |
|---|---|---|---|
| **Array / list** | read by position | read O(1), insert in the middle O(n), append O(1) | `list` |
| **Linked list** | cheap inserts at a known spot | read O(n), insert O(1) | write your own |
| **Stack** | last in, first out (undo, brackets) | push/pop O(1) | `list` with `append`/`pop` |
| **Queue / deque** | first in, first out | push/pop O(1) | `collections.deque` |
| **Hash table** | find by key | lookup/insert/delete O(1) average | `dict`, `set` |
| **Heap (priority queue)** | always get the smallest/biggest | push/pop O(log n), peek O(1) | `heapq` |
| **Binary search tree** | sorted data with inserts | O(log n) if balanced, O(n) if skewed | write your own |
| **Graph** | connections | adjacency list: O(V + E) memory | `dict` of lists |

**How a hash table works (the idea behind `dict` and `set`):** a **hash function** turns the key into a number; that number says which **bucket** (slot) to look in. Two keys can land in the same bucket (**collision**), and then the bucket holds a short list. If the buckets stay short, a lookup is O(1) *on average*.

### 2.3 Practice (after you know the matching Python)
Hash map: 1 Two Sum · Stack: 20 Valid Parentheses · Queue: 232 Implement Queue using Stacks · Linked list: 206 Reverse Linked List · Heap: 703 Kth Largest Element in a Stream · Tree: 104 Maximum Depth of Binary Tree, 700 Search in a BST

> Libraries like `deque` and `heapq` come after the core Python lessons: understand the structure first, then use the tool.

### ✅ Stage 2 explain-back
1. What are the two parts every recursion needs, and what happens without the first?
2. Why is `x in my_set` fast but `x in my_list` slow?
3. When would you pick a stack over a queue?

---

## 3. Stage 3: Searching and sorting 🟡

### 3.1 Searching
- **Linear search**: look at every item. O(n). Works on any list.
- **Binary search**: on a **sorted** list, look at the middle, throw away the half that cannot contain the answer, repeat. Each step halves the list, so **O(log n)**. (1,000,000 items → about 20 steps.)
- The skill is the **invariant**: "the answer, if it exists, is always between `low` and `high`". Off-by-one bugs live here. (You know this feeling from `<` vs `<=` in 347.)

### 3.2 Sorting: the family
| Algorithm | Idea | Time (worst) | Extra space | Stable? |
|---|---|---|---|---|
| Selection sort | pick the smallest, put it first, repeat | O(n²) | O(1) | no |
| Insertion sort | grow a sorted part, insert the next item into it | O(n²) (O(n) if nearly sorted) | O(1) | yes |
| Bubble sort | swap neighbours that are in the wrong order | O(n²) | O(1) | yes |
| **Merge sort** | split in half, sort each half, **merge** the two | **O(n log n)** | O(n) | yes |
| **Quicksort** | pick a **pivot**, put smaller left and bigger right, recurse | O(n log n) average, O(n²) worst | O(log n) | no |
| **Heap sort** | build a heap, pop the biggest again and again | O(n log n) | O(1) | no |
| Counting sort | count how many of each value (needs a small range) | O(n + range) | O(range) | yes |
| Radix sort | counting sort one digit at a time | O(d · (n + b)) | O(n + b) | yes |

**Stable** = items with equal keys keep their original order. It matters when you sort by one thing and then another.

### 3.3 The big result: you cannot beat n log n by comparing
Any sort that only **compares** items needs at least **Ω(n log n)** comparisons. (Reason: there are n! possible orders, and each comparison has only 2 answers, so you need at least log₂(n!) ≈ n log n questions.) Counting and radix sort escape the limit because they **don't compare**: they use the actual values.

Python's `sorted()` and `.sort()` use **Timsort**: a mix of merge sort and insertion sort that is fast on partly sorted data.

### 3.4 Selection (a smaller job than sorting)
"Find the k-th smallest" does not need a full sort. **Quickselect** uses the quicksort idea but only follows one side: O(n) average.

### 3.5 Practice
704 Binary Search · 912 Sort an Array (write merge sort yourself) · 75 Sort Colors · 215 Kth Largest Element (quickselect) · 33 Search in Rotated Sorted Array · 153 Find Minimum in Rotated Sorted Array

### ✅ Stage 3 explain-back
1. Why does binary search need a sorted list?
2. Why is merge sort O(n log n)? (Hint: how many times can you halve n, and how much work per level?)
3. What does "stable" mean, and when does it matter?
4. Why can counting sort beat the n log n limit?

---

## 4. Stage 4: Divide and conquer, and recurrences 🟡

### 4.1 The pattern
1. **Divide** the problem into smaller copies of itself.
2. **Conquer**: solve each copy (recursively; the smallest are the base case).
3. **Combine** the answers.

Examples: merge sort, quicksort, binary search, fast exponentiation (`x¹⁰ = (x⁵)²`), maximum subarray, closest pair of points, Karatsuba multiplication.

### 4.2 Recurrences: writing the cost as an equation
Merge sort: two halves plus a merge that costs n.
```
T(n) = 2 · T(n/2) + n
```
Three ways to solve a recurrence:
1. **Recursion tree**: draw the levels, add the work per level, add the levels. (Merge sort: log n levels × n work each = n log n.)
2. **Substitution**: guess the answer, prove it by induction.
3. **Master theorem**: a ready-made answer for `T(n) = a · T(n/b) + f(n)`:
   compare `f(n)` with `n^(log_b a)`:
   - `f` is **smaller** (by a polynomial) → `Θ(n^(log_b a))`
   - `f` is **the same** size → `Θ(n^(log_b a) · log n)`
   - `f` is **bigger** (and well-behaved) → `Θ(f(n))`

| Algorithm | a, b, f(n) | Result |
|---|---|---|
| Binary search | 1, 2, 1 | Θ(log n) |
| Merge sort | 2, 2, n | Θ(n log n) |
| Karatsuba multiply | 3, 2, n | Θ(n^1.585) |
| Strassen matrix multiply | 7, 2, n² | Θ(n^2.81) |

### 4.3 Practice
53 Maximum Subarray (also try the divide & conquer way) · 169 Majority Element · 50 Pow(x, n) · 23 Merge k Sorted Lists · 241 Different Ways to Add Parentheses

### ✅ Stage 4 explain-back
1. What are the three steps of divide and conquer?
2. Write the recurrence for merge sort and solve it with a recursion tree.
3. Why is binary search `T(n) = T(n/2) + 1`?

---

## 5. Stage 5: Greedy algorithms 🟡

**Greedy** = at each step take the choice that looks best *right now* and never go back.
It only works when two things are true:
1. **Greedy-choice property**: some best answer starts with the greedy choice.
2. **Optimal substructure**: after the choice, what is left is a smaller problem of the same kind.

### 5.1 How to *prove* a greedy is right: the exchange argument
Take any best answer. Show you can **swap** its first choice for the greedy choice **without making it worse**. Then the greedy choice is safe, and repeat.

### 5.2 Classics
| Problem | Greedy rule |
|---|---|
| Interval scheduling (most meetings in one room) | always pick the meeting that **ends first** |
| Fractional knapsack | take the best value-per-weight first |
| Huffman coding | always merge the two smallest-weight nodes |
| Minimum spanning tree (Kruskal / Prim) | add the cheapest edge that doesn't make a cycle |
| Dijkstra (shortest path, no negative edges) | settle the closest unsettled node |

### 5.3 When greedy FAILS (very important)
Coins `{1, 3, 4}`, make 6. Greedy takes 4 + 1 + 1 = **3 coins**. The best is 3 + 3 = **2 coins**. For these coins you need **DP** (stage 6). Always test a greedy idea on a small counter-example before you trust it.

### 5.4 You have already done this
1689 Deci-Binary (max digit) · 1561 Maximum Coins (sort, take every second) · 2405 Optimal Partition (cut only when forced). Go back and ask: *what is the exchange argument for each?*

### 5.5 Practice
455 Assign Cookies · 435 Non-overlapping Intervals · 55 Jump Game · 45 Jump Game II · 134 Gas Station · 253 Meeting Rooms II · 763 Partition Labels

### ✅ Stage 5 explain-back
1. What two properties must hold for greedy to be correct?
2. Give a small example where greedy gives the wrong answer.
3. What is an exchange argument, in one sentence?

---

## 6. Stage 6: Dynamic programming (DP) 🟡→🔴

**DP** = solve a big problem by solving **small overlapping pieces once** and **remembering** the answers. It needs:
1. **Overlapping subproblems**: the same small question comes up again and again.
2. **Optimal substructure**: the best answer is built from best answers to the pieces.

### 6.1 The same idea, two styles
Fibonacci without memory is O(2ⁿ): it asks `fib(3)` again and again. With memory it is O(n).
```python
# Top-down = recursion + memo (a dictionary)
memo = {}
def fib(n):
    if n <= 1:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]

# Bottom-up = fill a table from the small cases (no recursion)
def fib2(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

### 6.2 The 5-step DP recipe
1. **State**: what do I need to know to describe a sub-problem? (`dp[i]` = best answer for the first `i` items)
2. **Meaning**: say in one sentence what `dp[i]` holds.
3. **Transition**: how is `dp[i]` built from smaller states?
4. **Base cases**: the starting values.
5. **Order and answer**: fill order (small → big), and which cell is the answer.

Then **optimise space** (often you only need the last row or two values).

### 6.3 The classic ladder
| Level | Problem | State |
|---|---|---|
| 🟢 | Climbing stairs, House robber | `dp[i]` = best with the first i |
| 🟡 | Coin change (fewest coins) | `dp[amount]` |
| 🟡 | 0/1 Knapsack | `dp[item][capacity]` |
| 🟡 | Longest increasing subsequence | `dp[i]` = best ending at i |
| 🟡 | Longest common subsequence | `dp[i][j]` = first i of A, first j of B |
| 🟡 | Edit distance | `dp[i][j]` = cost to turn A[:i] into B[:j] |
| 🔴 | Matrix chain multiplication | `dp[i][j]` = best for the range i..j |
| 🔴 | Bitmask DP (travelling salesman for ~20 cities) | `dp[mask][last]` |
| 🔴 | DP on trees, digit DP, DP with a data structure on top | varies |

### 6.4 Practice
70 Climbing Stairs · 198 House Robber · 322 Coin Change · 62 Unique Paths · 300 Longest Increasing Subsequence · 1143 Longest Common Subsequence · 72 Edit Distance · 416 Partition Equal Subset Sum · 139 Word Break · 847 Shortest Path Visiting All Nodes (bitmask)

### ✅ Stage 6 explain-back
1. What two things must a problem have for DP to work?
2. What is the difference between memoization and tabulation?
3. For one problem of your choice, say the state and the transition in plain words.

---

## 7. Stage 7: Graph algorithms 🟡→🔴

A **graph** is nodes (**vertices, V**) joined by lines (**edges, E**). Edges can have a direction and a cost. Store it as an **adjacency list**: a dict of lists, `graph[a] = [b, c]`.

### 7.1 The ladder
| Topic | Idea | Time |
|---|---|---|
| **BFS** (breadth-first search) | visit nearest first, with a **queue**; shortest path when every edge costs the same | O(V + E) |
| **DFS** (depth-first search) | go as deep as possible, then back up (recursion or a **stack**) | O(V + E) |
| Connected components, flood fill | run BFS/DFS from every unvisited node | O(V + E) |
| Cycle detection | DFS with "currently on my path" marks | O(V + E) |
| **Topological sort** | order the tasks so every dependency comes first (only for graphs with no cycle) | O(V + E) |
| **Union-Find** (disjoint sets) | merge groups and ask "same group?" in almost O(1) | O(α(n)) per operation |
| **MST**: Kruskal / Prim | cheapest set of edges that connects everything | O(E log E) |
| **Dijkstra** | shortest path with **non-negative** costs, uses a heap | O((V + E) log V) |
| **Bellman–Ford** | shortest path that allows negative costs, detects negative cycles | O(V · E) |
| **Floyd–Warshall** | shortest path between **all** pairs (a DP) | O(V³) |
| SCC (Tarjan / Kosaraju) | groups where every node can reach every other | O(V + E) |
| **Max flow** (Ford–Fulkerson, Edmonds–Karp, Dinic) | how much "stuff" fits from a source to a sink | O(V · E²) for Edmonds–Karp |
| **Bipartite matching** | pair items from two groups, as many as possible | via max flow |

### 7.2 Key facts to remember
- BFS gives the **fewest edges**; Dijkstra gives the **cheapest cost**. They are not interchangeable once edges have different costs.
- **Max-flow = min-cut**: the most you can send equals the cheapest set of edges whose removal blocks everything.
- Many "grid" problems are graphs in disguise (each cell is a node, neighbours are edges).

### 7.3 Practice
200 Number of Islands · 207 Course Schedule · 785 Is Graph Bipartite · 684 Redundant Connection · 743 Network Delay Time · 787 Cheapest Flights Within K Stops · 1584 Min Cost to Connect All Points

### ✅ Stage 7 explain-back
1. When is BFS the right shortest-path tool, and when is it wrong?
2. Why can't Dijkstra handle a negative edge?
3. What does a topological order mean, and when does one not exist?

---

## 8. Stage 8: Backtracking and exhaustive search 🟡

**Backtracking** = build an answer one choice at a time; if the choice cannot lead to a solution, **undo it** and try the next. It is DFS over the tree of *all possible choices*, with **pruning** (cutting branches early).

```
choose → explore (recurse) → un-choose
```

- Time is often exponential. Pruning is what makes it usable.
- **Branch and bound**: like backtracking, but also keeps the best score so far and cuts any branch that cannot beat it.
- **Meet in the middle**: split the problem in two halves, solve each (2^(n/2)), then combine, instead of 2ⁿ.

Practice: 78 Subsets · 46 Permutations · 39 Combination Sum · 79 Word Search · 51 N-Queens · 37 Sudoku Solver

### ✅ Stage 8 explain-back
1. What is the "choose, explore, un-choose" loop, in your own words?
2. How does pruning change the running time?

---

## 9. Stage 9: Strings, numbers and geometry 🔴

### Strings
- **KMP / Z-function**: find a pattern in a text in O(n + m) by never re-reading text you already matched.
- **Rabin–Karp**: compare **hashes** of windows (a rolling hash) instead of the text itself.
- **Trie** (prefix tree): store many words so you can search by prefix quickly.
- **Suffix array / suffix automaton** (advanced): answer many substring questions fast.

### Number theory
- **GCD** by Euclid's algorithm (`gcd(a, b) = gcd(b, a % b)`), O(log n).
- **Modular arithmetic** and **fast exponentiation** (`x^n mod m` in O(log n)).
- **Sieve of Eratosthenes**: all primes up to n in about O(n log log n).
- Prime tests, modular inverse, Chinese remainder theorem (later).

### Geometry (computational)
- **Convex hull** (Graham scan / Andrew's monotone chain), **line sweep**, closest pair of points.

Practice: 28 Find the Index of the First Occurrence in a String (KMP) · 208 Implement Trie · 204 Count Primes · 50 Pow(x, n) · your parked contest problem 4098 GCD-Connected Array

---

## 10. Stage 10: Advanced analysis and data structures 🔴

### Amortized analysis
The **average cost per operation over a whole series**, with no probability involved. Example: a dynamic array that doubles when full. One append sometimes costs O(n), but over n appends the *total* is O(n), so **each append is O(1) amortized**. Three methods: **aggregate**, **accounting** (a bank of "credits"), **potential**.

### Randomized algorithms
- **Las Vegas**: always correct, running time is random (randomized quicksort: expected O(n log n)).
- **Monte Carlo**: fast, but correct only with high probability (Miller–Rabin primality test).
- **Hashing** and **reservoir sampling** are everyday examples.

### Data structures for range questions
- **Prefix sums**: range sum in O(1) after O(n) set-up. (Your running sum, LeetCode 1480, is the seed.)
- **Fenwick tree** and **segment tree**: range query and point update in O(log n).
- **Sparse table**: range minimum in O(1) on data that never changes.
- **Balanced BSTs** (AVL, red-black), **heaps**, **LRU cache** (hash map + linked list), **monotonic stack/queue**.

Practice: 146 LRU Cache · 295 Find Median from Data Stream · 239 Sliding Window Maximum · 84 Largest Rectangle in Histogram · 307 Range Sum Query Mutable

---

## 11. Stage 11: Hard problems and complexity theory 🔴

- **P**: problems solvable in polynomial time (n, n², n³, ...).
- **NP**: problems where a proposed answer can be **checked** quickly.
- **NP-hard**: at least as hard as everything in NP. **NP-complete** = in NP *and* NP-hard.
- **Reduction**: a way to turn problem A into problem B, so "if I could solve B quickly, I could solve A quickly". This is how you *prove* something is hard.
- Starting points: **SAT**, **3-SAT**, **Clique**, **Vertex cover**, **Subset sum**, **Travelling salesman**.
- **P vs NP** (is every quickly-checkable problem also quickly solvable?) is still **unsolved**.

**What to do with a hard problem** (you cannot just give up):
| Tool | Idea |
|---|---|
| Exact exponential search | backtracking, bitmask DP, branch and bound for small n |
| **Approximation algorithm** | fast, with a **proven** guarantee (vertex cover: at most 2× the best) |
| **Heuristics** | local search, simulated annealing, genetic algorithms: no guarantee, often good |
| Special cases | the general problem is hard, but *your* inputs may be easy (trees, small numbers) |

Also know that some problems are **undecidable** (no algorithm can ever solve them), such as the Halting Problem.

### ✅ Stage 11 explain-back
1. What is the difference between "hard to solve" and "easy to check"?
2. What does a reduction prove?
3. Give one real situation where an approximation with a guarantee beats an exact algorithm.

---

## 12. Stage 12: Expert territory 🔴

Pick these up when stages 1–11 feel solid:
- **Linear programming** and duality; flows and matchings as special cases.
- **FFT** (fast multiplication of polynomials and big numbers in O(n log n)).
- **Online algorithms** (decisions without seeing the future; "competitive ratio").
- **Streaming and sketching** (count huge data in tiny memory), **external-memory** and **parallel** algorithms.
- **Persistent and advanced data structures**, **computational geometry** in depth.
- **Reading papers**, **proving** your own algorithms correct, and **teaching** what you learned. Teaching on camera is the strongest test of understanding you have.

---

## 13. Books, courses and tools

| Resource | Level | Why |
|---|---|---|
| *Algorithms Illuminated* (Tim Roughgarden) | 🟢 | the gentlest explanations, in 4 short volumes |
| *Grokking Algorithms* (Aditya Bhargava) | 🟢 | pictures and Python, a very easy first read |
| *Algorithms* (Dasgupta, Papadimitriou, Vazirani) | 🟡 | short, clear, covers all the stages |
| *Introduction to Algorithms* (CLRS) | 🟡→🔴 | the standard reference: proofs and depth |
| *Algorithm Design* (Kleinberg, Tardos) | 🟡→🔴 | the best on **design thinking** (greedy, DP, flow) |
| *The Algorithm Design Manual* (Steven Skiena) | 🟡 | practical, with a catalogue of problems |
| *Competitive Programmer's Handbook* (Antti Laaksonen) | 🟡 | free PDF, compact, great for contests |
| MIT OpenCourseWare 6.006 and 6.046J | 🟡→🔴 | full university lectures (free) |
| Princeton *Algorithms* (Sedgewick and Wayne) | 🟡 | clear code + analysis |
| NPTEL "Design and Analysis of Algorithms" (IIT) | 🟡 | free, Indian university style |
| **VisuAlgo** (visualgo.net) | 🟢 | animations of sorting, trees, graphs |

*(Check that each course and edition is still available; names and links change.)*

---

## 14. Weekly rhythm (fits your 10–12 h of weekday study)

| When | What | Time |
|---|---|---|
| Mon–Thu | one **concept**: read, trace by hand, write from scratch | 2 h each day |
| Mon–Fri | **1 LeetCode** (+ 1 HackerRank) on the stage you are in | 1 h |
| Fri | **explain-back** of the week's idea out loud, log alternatives in `approaches.md` | 1 h |
| Weekend (bonus) | contest, or **redo an old problem a different way** (for example 442 with sign-flip) | any |
| Every Sunday | the weekly review: retry every ❌, one fresh problem from an earlier stage | 45 min |

**Rules that make experts:**
1. **Think on paper before typing.** Draw the input, do two steps by hand.
2. **Always state the time and the space** of every accepted solution. Say them out loud.
3. **Always ask for a better way**, even after Accepted. That habit is the *analysis* in DAA.
4. **Redo, don't just re-read.** Re-solve old problems from scratch a week and a month later.
5. **Explain-back wins.** If you can't teach it, you don't know it yet.

---

## 15. Mastery checklist (tick as you go)

| Stage | 🟢 can explain | 🟡 can write | 🔴 can prove / teach |
|---|---|---|---|
| 1 Analysis | | | |
| 2 Recursion + data structures | | | |
| 3 Searching + sorting | | | |
| 4 Divide & conquer | | | |
| 5 Greedy | | | |
| 6 Dynamic programming | | | |
| 7 Graphs | | | |
| 8 Backtracking | | | |
| 9 Strings, numbers, geometry | | | |
| 10 Amortized, randomized, range structures | | | |
| 11 Complexity theory | | | |
| 12 Expert topics | | | |

---

## 16. Glossary

| Term | Meaning |
|---|---|
| **n** | the size of the input |
| **Big-O** | an upper limit on how fast the steps grow |
| **Θ / Ω** | exact growth / lower limit |
| **Worst / best / average case** | the most / fewest / typical steps over all inputs of size n |
| **Amortized** | average cost per operation over a whole series |
| **Recurrence** | an equation that writes T(n) using T of smaller inputs |
| **Invariant** | a fact that stays true on every round of a loop |
| **Greedy** | take the best-looking choice now, never undo it |
| **Memoization** | remember answers to sub-problems so you don't recompute |
| **Pruning** | stop exploring a branch that cannot work |
| **Polynomial time** | steps grow like nᶜ for a fixed c (considered "fast") |
| **NP-complete** | the hardest kind of problem in NP; a quick answer to one gives a quick answer to all |
| **Reduction** | turning one problem into another to compare their difficulty |
| **Heuristic** | a rule of thumb that works well but has no guarantee |
