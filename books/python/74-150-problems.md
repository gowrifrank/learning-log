# The plan: 150 problems in 15 weeks
> Ten a week, sorted so that each one gets a little help from the one before.

::: story The staircase to the signal box
The signal box stands on a hill. 150 steps. On the first day Meera runs up, is out of breath after 60, and turns back.

"How do *you* do it, every morning?" she asks the signalman.

"Ten steps, look around, ten steps. And I don't count the ones above me. Only the ones I've done."
:::

You don't need 1,000 problems. You need about 150 good ones that you **really** know: solved yourself, explained out loud, written again a week later. The names and numbers are those from LeetCode; all of them can be opened there without paying (as of December 2026).

●: easy · ●●: medium · ●●●: hard

## A week

| Day | What | Minutes |
|---|---|---|
| Mon | read the chapter again, "I can…" list, 2 problems | 60–90 |
| Tue – Thu | 2 problems each, out loud | 60 |
| Fri | 2 problems, one of them with a 25-minute clock | 60 |
| Sat | **only old ones**: whatever the box below gives you | 45 |
| Sun | nothing. Really | 0 |

No time this week? Then five problems instead of ten, and the plan takes 30 weeks. That's fine. What isn't fine: two problems on one evening, and then nothing for three weeks.

## For each problem

1. 5 minutes: understand, an example of your own, look at n.
2. Up to 30 minutes: try on your own (chapter 72). First the slow one, then a better one.
3. Stuck? Read **only the first idea** of a solution, close it, go on.
4. Working? Time, memory, edge cases, and one sentence: *"The sign was …"*
5. Tick it: ☑ solved alone, ◪ with help, ☐ not yet.

## The box that knows when you forget

You forget everything you don't repeat, and always in the same way: quickly at first, then more slowly. So repeat at growing distances. If it went well: twice as long until the next time. If not: tomorrow again. That's all there is to it, and here's your helper (a heap, chapter 54):

```python
import heapq
from datetime import date, timedelta

class Box:
    def __init__(self): self.heap = []                                 # (due day, distance in days, problem)
    def add(self, problem, day): heapq.heappush(self.heap, (day + timedelta(1), 1, problem))
    def today(self, day): return [p for d, _, p in sorted(self.heap) if d <= day]
    def result(self, problem, day, well):
        entry = next(e for e in self.heap if e[2] == problem)
        self.heap.remove(entry); heapq.heapify(self.heap)
        gap = min(entry[1] * (3 if entry[1] == 1 else 2), 60) if well else 1
        heapq.heappush(self.heap, (day + timedelta(gap), gap, problem))

box, day = Box(), date(2030, 1, 1)
box.add("1 Two Sum", day); box.add("128 Longest Consecutive Sequence", day)
for well in (True, True, False, True, True, True):
    d = min(e[0] for e in box.heap if e[2].startswith("128"))
    box.result("128 Longest Consecutive Sequence", d, well)
    print(d.strftime("%d %b"), "good " if well else "stuck", end=" | ")
print("\nnext:", max(box.heap)[0].strftime("%d %b"), "· due on 2 Jan:", box.today(date(2030, 1, 2)))
```
```out
02 Jan good  | 05 Jan good  | 11 Jan stuck | 12 Jan good  | 15 Jan good  | 21 Jan good  |
next: 02 Feb · due on 2 Jan: ['1 Two Sum']
```

Paper works just as well: five compartments in a shoe box: tomorrow, 3 days, a week, two weeks, a month.

## The 150

### Week 1: Rows and drawers (chapters 40–42)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 1 Two Sum | ● |
| ☐ | 217 Contains Duplicate | ● |
| ☐ | 242 Valid Anagram | ● |
| ☐ | 49 Group Anagrams | ●● |
| ☐ | 128 Longest Consecutive Sequence | ●● |
| ☐ | 238 Product of Array Except Self | ●● |
| ☐ | 169 Majority Element | ● |
| ☐ | 347 Top K Frequent Elements | ●● |
| ☐ | 189 Rotate Array | ●● |
| ☐ | 41 First Missing Positive | ●●● |

### Week 2: Texts and grids (chapters 41, 9)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 14 Longest Common Prefix | ● |
| ☐ | 58 Length of Last Word | ● |
| ☐ | 8 String to Integer (atoi) | ●● |
| ☐ | 36 Valid Sudoku | ●● |
| ☐ | 48 Rotate Image | ●● |
| ☐ | 54 Spiral Matrix | ●● |
| ☐ | 73 Set Matrix Zeroes | ●● |
| ☐ | 387 First Unique Character in a String | ● |
| ☐ | 205 Isomorphic Strings | ● |
| ☐ | 443 String Compression | ●● |

### Week 3: Two fingers (chapter 43)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 125 Valid Palindrome | ● |
| ☐ | 167 Two Sum II - Input Array Is Sorted | ●● |
| ☐ | 283 Move Zeroes | ● |
| ☐ | 26 Remove Duplicates from Sorted Array | ● |
| ☐ | 88 Merge Sorted Array | ● |
| ☐ | 15 3Sum | ●● |
| ☐ | 11 Container With Most Water | ●● |
| ☐ | 75 Sort Colors | ●● |
| ☐ | 42 Trapping Rain Water | ●●● |
| ☐ | 977 Squares of a Sorted Array | ● |

### Week 4: Windows and running totals (chapters 44, 45)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 643 Maximum Average Subarray I | ● |
| ☐ | 3 Longest Substring Without Repeating Characters | ●● |
| ☐ | 209 Minimum Size Subarray Sum | ●● |
| ☐ | 424 Longest Repeating Character Replacement | ●● |
| ☐ | 567 Permutation in String | ●● |
| ☐ | 76 Minimum Window Substring | ●●● |
| ☐ | 560 Subarray Sum Equals K | ●● |
| ☐ | 974 Subarray Sums Divisible by K | ●● |
| ☐ | 525 Contiguous Array | ●● |
| ☐ | 1094 Car Pooling | ●● |

### Week 5: Piles and rows (chapters 46, 47)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 20 Valid Parentheses | ● |
| ☐ | 155 Min Stack | ●● |
| ☐ | 150 Evaluate Reverse Polish Notation | ●● |
| ☐ | 739 Daily Temperatures | ●● |
| ☐ | 496 Next Greater Element I | ● |
| ☐ | 394 Decode String | ●● |
| ☐ | 853 Car Fleet | ●● |
| ☐ | 84 Largest Rectangle in Histogram | ●●● |
| ☐ | 239 Sliding Window Maximum | ●●● |
| ☐ | 232 Implement Queue using Stacks | ● |

### Week 6: Treasure hunts (chapter 48)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 206 Reverse Linked List | ● |
| ☐ | 21 Merge Two Sorted Lists | ● |
| ☐ | 141 Linked List Cycle | ● |
| ☐ | 142 Linked List Cycle II | ●● |
| ☐ | 19 Remove Nth Node From End of List | ●● |
| ☐ | 2 Add Two Numbers | ●● |
| ☐ | 143 Reorder List | ●● |
| ☐ | 138 Copy List with Random Pointer | ●● |
| ☐ | 287 Find the Duplicate Number | ●● |
| ☐ | 25 Reverse Nodes in k-Group | ●●● |

### Week 7: Halving and sorting (chapters 50, 51)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 704 Binary Search | ● |
| ☐ | 35 Search Insert Position | ● |
| ☐ | 34 Find First and Last Position of Element in Sorted Array | ●● |
| ☐ | 74 Search a 2D Matrix | ●● |
| ☐ | 33 Search in Rotated Sorted Array | ●● |
| ☐ | 153 Find Minimum in Rotated Sorted Array | ●● |
| ☐ | 875 Koko Eating Bananas | ●● |
| ☐ | 162 Find Peak Element | ●● |
| ☐ | 981 Time Based Key-Value Store | ●● |
| ☐ | 4 Median of Two Sorted Arrays | ●●● |

### Week 8: Trees (chapters 49, 52)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 104 Maximum Depth of Binary Tree | ● |
| ☐ | 226 Invert Binary Tree | ● |
| ☐ | 100 Same Tree | ● |
| ☐ | 543 Diameter of Binary Tree | ● |
| ☐ | 110 Balanced Binary Tree | ● |
| ☐ | 102 Binary Tree Level Order Traversal | ●● |
| ☐ | 199 Binary Tree Right Side View | ●● |
| ☐ | 236 Lowest Common Ancestor of a Binary Tree | ●● |
| ☐ | 105 Construct Binary Tree from Preorder and Inorder Traversal | ●● |
| ☐ | 124 Binary Tree Maximum Path Sum | ●●● |

### Week 9: Search trees, heaps, tries (chapters 53–55)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 98 Validate Binary Search Tree | ●● |
| ☐ | 230 Kth Smallest Element in a BST | ●● |
| ☐ | 235 Lowest Common Ancestor of a Binary Search Tree | ●● |
| ☐ | 108 Convert Sorted Array to Binary Search Tree | ● |
| ☐ | 703 Kth Largest Element in a Stream | ● |
| ☐ | 973 K Closest Points to Origin | ●● |
| ☐ | 621 Task Scheduler | ●● |
| ☐ | 295 Find Median from Data Stream | ●●● |
| ☐ | 208 Implement Trie (Prefix Tree) | ●● |
| ☐ | 212 Word Search II | ●●● |

### Week 10: Try it and take it back (chapter 56)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 78 Subsets | ●● |
| ☐ | 90 Subsets II | ●● |
| ☐ | 46 Permutations | ●● |
| ☐ | 39 Combination Sum | ●● |
| ☐ | 40 Combination Sum II | ●● |
| ☐ | 17 Letter Combinations of a Phone Number | ●● |
| ☐ | 22 Generate Parentheses | ●● |
| ☐ | 79 Word Search | ●● |
| ☐ | 131 Palindrome Partitioning | ●● |
| ☐ | 51 N-Queens | ●●● |

### Week 11: Greedy and intervals (chapters 57, 58)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 53 Maximum Subarray | ●● |
| ☐ | 55 Jump Game | ●● |
| ☐ | 45 Jump Game II | ●● |
| ☐ | 134 Gas Station | ●● |
| ☐ | 763 Partition Labels | ●● |
| ☐ | 846 Hand of Straights | ●● |
| ☐ | 56 Merge Intervals | ●● |
| ☐ | 57 Insert Interval | ●● |
| ☐ | 435 Non-overlapping Intervals | ●● |
| ☐ | 452 Minimum Number of Arrows to Burst Balloons | ●● |

### Week 12: Graphs I (chapters 61, 62)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 200 Number of Islands | ●● |
| ☐ | 695 Max Area of Island | ●● |
| ☐ | 994 Rotting Oranges | ●● |
| ☐ | 417 Pacific Atlantic Water Flow | ●● |
| ☐ | 133 Clone Graph | ●● |
| ☐ | 207 Course Schedule | ●● |
| ☐ | 210 Course Schedule II | ●● |
| ☐ | 547 Number of Provinces | ●● |
| ☐ | 684 Redundant Connection | ●● |
| ☐ | 721 Accounts Merge | ●● |

### Week 13: Graphs II, bits, maths (chapters 59, 60, 63, 64)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 127 Word Ladder | ●●● |
| ☐ | 743 Network Delay Time | ●● |
| ☐ | 787 Cheapest Flights Within K Stops | ●● |
| ☐ | 1631 Path With Minimum Effort | ●● |
| ☐ | 1584 Min Cost to Connect All Points | ●● |
| ☐ | 778 Swim in Rising Water | ●●● |
| ☐ | 136 Single Number | ● |
| ☐ | 338 Counting Bits | ● |
| ☐ | 50 Pow(x, n) | ●● |
| ☐ | 202 Happy Number | ● |

### Week 14: Dynamic programming I (chapter 65)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 70 Climbing Stairs | ● |
| ☐ | 746 Min Cost Climbing Stairs | ● |
| ☐ | 198 House Robber | ●● |
| ☐ | 213 House Robber II | ●● |
| ☐ | 322 Coin Change | ●● |
| ☐ | 139 Word Break | ●● |
| ☐ | 152 Maximum Product Subarray | ●● |
| ☐ | 300 Longest Increasing Subsequence | ●● |
| ☐ | 91 Decode Ways | ●● |
| ☐ | 416 Partition Equal Subset Sum | ●● |

### Week 15: Dynamic programming II and the finale (chapters 66–71)

| ✓ | Problem | Level |
|---|---|---|
| ☐ | 62 Unique Paths | ●● |
| ☐ | 1143 Longest Common Subsequence | ●● |
| ☐ | 72 Edit Distance | ●● |
| ☐ | 518 Coin Change II | ●● |
| ☐ | 309 Best Time to Buy and Sell Stock with Cooldown | ●● |
| ☐ | 312 Burst Balloons | ●●● |
| ☐ | 5 Longest Palindromic Substring | ●● |
| ☐ | 146 LRU Cache | ●● |
| ☐ | 460 LFU Cache | ●●● |
| ☐ | 307 Range Sum Query - Mutable | ●● |

## Milestones

| After week | You can … |
|---|---|
| 2 | solve easy problems without looking anything up |
| 4 | recognise "two fingers", "window" and "running totals" by their words |
| 7 | write binary search without an off-by-one mistake |
| 9 | walk through any tree, in four ways |
| 13 | see a graph where no graph is mentioned |
| 15 | find a state and a rule, and write a table from them |

If a milestone doesn't hold: stay another week. Nobody checks up on you, and the next staircase stands on this one.

::: warn Three ways to fool yourself
1. **Collecting:** 400 problems ticked, none repeated. After two months, 30 are left.
2. **Only what's comfortable:** the tenth list problem feels good and teaches nothing.
3. **Comparing:** somebody online did 1,200. Good for them. Your number is the one from last week.
:::

::: tip And after that?
Every week two new ones and three old ones, mixed, **without knowing the topic**. That's exactly the situation in an interview: nobody tells you the chapter. And if you like it: join one of the weekly puzzle rounds. You'll meet people who love the same riddles.
:::

::: can I can …
- name my fixed place and my fixed time for practising
- solve a problem from last week from an empty file
- say for ten problems: "The sign was …"
:::

::: quiz
Q: You looked at the solution of a problem and understood it. When do you tick it?
A: Not today. Tomorrow, when you've written it from an empty file.
Q: Why does the box double the distance?
A: Each repetition makes you forget more slowly. Repeating just before you'd forget costs the least time.
Q: You've had no time for two weeks. Where do you go on?
A: With the old ones that are due. New ones only when these work.
:::
