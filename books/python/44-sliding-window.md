# Sliding window: looking out of the train
> The window moves on. One tree comes in at the front, one goes out at the back. Nobody counts all the trees again.

::: story The best hour
Uncle Raju wants to know: in which three hours in a row did he sell the most tea? He adds 12 + 18 + 30, then 18 + 30 + 25, then 30 + 25 + 9 … "Stop!" says Meera. "The 18 and the 30 are in both. Take the old sum, **add** the new hour, **take away** the oldest."
:::

## Fixed width

```python
def best_hours(a, k):
    now = best = sum(a[:k])
    for i in range(k, len(a)):
        now += a[i] - a[i - k]                 # in at the front, out at the back
        best = max(best, now)
    return best

print(best_hours([12, 18, 30, 25, 9, 40, 11], 3))
```
```out
74
```

O(n) instead of O(n · k). With k = 1,000 that's a thousand times less work.

## Width that breathes

The more interesting kind: *the longest piece in which something holds*. The right edge moves on step by step. If the rule is broken, the left edge follows until it holds again.

**The longest piece without a repeated letter:**

```python
def longest_unique(s):
    inside, left, best = set(), 0, 0
    for right, c in enumerate(s):
        while c in inside:                     # rule broken: shrink from the left
            inside.remove(s[left]); left += 1
        inside.add(c)
        best = max(best, right - left + 1)     # now the rule holds
    return best

print(longest_unique("abcabcbb"), longest_unique("pwwkew"), longest_unique(""))
```
```out
3 3 0
```

```array
a b c a b c b b | 0,1,2 | left=0 right=2
a b c a b c b b | 1,2,3 | left=1 right=3
a b c a b c b b | 2,3,4 | left=2 right=4
```

A `while` in a `for`, and still O(n)? Yes: `left` never goes back. Over the whole run it moves at most n steps. Both edges together: 2n.

## The recipe

```py
left = 0
for right, x in enumerate(a):
    # 1. take x into the window
    while (the_rule_is_broken):
        # 2. take a[left] out of the window
        left += 1
    # 3. now the rule holds: is this window the best one?
```

You only need to think about three things: *What do I remember about the window? When is the rule broken? Longest or shortest?*

For **"shortest piece that has everything"** you turn the recipe round: shrink **as long as it still holds**, and write down the best *inside* the while.

```python
def shortest_with_sum(a, goal):
    """the shortest piece whose sum is at least goal (all numbers positive)"""
    left = now = 0; best = len(a) + 1
    for right, x in enumerate(a):
        now += x
        while now >= goal:                     # holds: write down, then try smaller
            best = min(best, right - left + 1)
            now -= a[left]; left += 1
    return best if best <= len(a) else 0

print(shortest_with_sum([2, 3, 1, 2, 4, 3], 7))
```
```out
2
```

## The hard classic: smallest window with all letters

In `"ADOBECODEBANC"`, find the shortest piece that contains A, B and C.

```python
from collections import Counter

def min_window(s, t):
    need, missing = Counter(t), len(t)         # missing: how many letters are still to come
    left, best = 0, ""
    for right, c in enumerate(s):
        if need[c] > 0: missing -= 1
        need[c] -= 1                           # below 0: more than needed
        while missing == 0:
            if not best or right - left + 1 < len(best): best = s[left:right + 1]
            need[s[left]] += 1
            if need[s[left]] > 0: missing += 1       # now an important one is gone
            left += 1
    return best

print(min_window("ADOBECODEBANC", "ABC"), min_window("aa", "aaa") == "")
```
```out
BANC True
```

`missing` is the clever part. Instead of comparing two dicts at every step, one number says whether everything is there.

## The largest in the window

*For every window of width k: which is the largest?* When the largest one leaves at the back, who's next? For this you keep a queue of **candidates**: whoever is smaller **and** older than someone else can never become the largest again. Out with them.

```python
from collections import deque

def window_max(a, k):
    q, out = deque(), []                       # places; their values get smaller and smaller
    for i, x in enumerate(a):
        while q and a[q[-1]] <= x: q.pop()     # older and smaller: no chance any more
        q.append(i)
        if q[0] <= i - k: q.popleft()          # has left the window
        if i >= k - 1: out.append(a[q[0]])
    return out

print(window_max([1, 3, -1, -3, 5, 3, 6, 7], 3))
```
```out
[3, 3, 5, 5, 6, 7]
```

O(n): each number goes in once and out once. This "monotonic queue" comes back in chapters 46 and 47.

::: warn When the window doesn't work
The recipe needs a promise: *making the window larger only ever makes the sum larger* (or the rule only ever harder). With **negative numbers** this promise is broken: taking away a −5 makes the sum larger. Then prefix sums with a dict help, next chapter.
:::

::: job In the interview
Key words: **"substring"**, **"subarray"**, **"in a row"**, together with *longest, shortest, at most k*. Say aloud: *"left never moves back, so it's O(n) in total."*

| Problem | Window remembers |
|---|---|
| 643 Maximum Average Subarray I | the sum |
| 121 Best Time to Buy and Sell Stock | the cheapest price so far |
| 3 Longest Substring Without Repeating | set of letters |
| 424 Longest Repeating Character Replacement | counts, and the most frequent |
| 567 Permutation in String, 438 Find All Anagrams | 26 boxes, fixed width |
| 209 Minimum Size Subarray Sum | the sum |
| 76 Minimum Window Substring | need and missing |
| 239 Sliding Window Maximum | queue of candidates |
| 1004 Max Consecutive Ones III | number of zeros |
:::

::: can I can …
- [ ] write the recipe from memory
- [ ] say when I write down the best: for "longest" after the while, for "shortest" inside it
- [ ] explain why it's O(n) although there are two loops
- [ ] say why negative numbers spoil it
:::

::: quiz
Q: A window of width 4 moves on by one place. How many additions and subtractions are necessary?
A: One of each: add the new one, take away the oldest one. The width doesn't matter.
Q: What does `right - left + 1` say?
A: How wide the window is, both edges included.
Q: In `window_max`, why may the smaller older one be thrown away?
A: It leaves the window earlier than the larger new one. As long as it's in there, the larger one is too. So it can never be the largest.
Q: "Longest piece with at most 2 different letters." What do you remember?
A: A counter per letter. Rule broken: more than 2 letters with a count above 0.
:::
