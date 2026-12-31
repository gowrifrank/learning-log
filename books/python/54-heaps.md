# Heaps: whoever is most urgent comes first
> Not everything has to be in order. Often it's enough to know who's next.

::: story In the hospital
In the emergency room it isn't "whoever came first". A broken arm waits, a heart attack goes first. The nurse doesn't have to sort all the patients. She only ever has to know: **who's the most urgent now?**

This is called a *priority queue*. The clever way to build one is a **heap**.
:::

```python
import heapq

room = []
for urgent, name in [(3, "broken arm"), (1, "heart"), (5, "cough"), (2, "burn")]:
    heapq.heappush(room, (urgent, name))               # smallest number = most urgent
print([heapq.heappop(room)[1] for _ in range(4)])
```
```out
['heart', 'burn', 'broken arm', 'cough']
```

| What | Cost |
|---|---|
| look at the smallest: `h[0]` | O(1) |
| `heappush`, `heappop` | O(log n) |
| `heapify(list)`: make a heap from a list | **O(n)** |
| searching for any other one | O(n) |

## How it looks inside

A tree with a single rule: **every parent is smaller than (or equal to) its children.** Nothing is said about left and right. So the smallest is at the top.

And the tree lies in a normal list, without arrows! Children of place i: `2i + 1` and `2i + 2`. Parent: `(i − 1) // 2`.

```tree
1 3 2 7 4 5 9
```

```array
1 3 2 7 4 5 9 | 1,3,4 | parent=1
```

```python
class Heap:
    def __init__(self): self.a = []
    def push(self, x):
        a = self.a; a.append(x); i = len(a) - 1
        while i and a[(i - 1) // 2] > a[i]:            # smaller than my parent? swap, climb up
            p = (i - 1) // 2; a[i], a[p] = a[p], a[i]; i = p
    def pop(self):
        a = self.a; a[0], a[-1] = a[-1], a[0]; top = a.pop(); i = 0
        while True:                                    # the last one sits at the top: let it sink
            kids = [k for k in (2 * i + 1, 2 * i + 2) if k < len(a)]
            k = min(kids, key=a.__getitem__, default=None)
            if k is None or a[k] >= a[i]: return top   # nobody below, or everyone below is larger
            a[i], a[k] = a[k], a[i]; i = k

h = Heap()
for x in (5, 3, 8, 1, 9, 2): h.push(x)
print(h.a[:], [h.pop() for _ in range(6)])
```
```out
[1, 3, 2, 5, 9, 8] [1, 2, 3, 5, 8, 9]
```

Climb up, sink down: always along *one* branch, so log n steps.

::: warn Three traps in Python
1. `heapq` only knows the **smallest**. For the largest: put in `-x`. (Since Python 3.14 there are also `heappush_max` and `heappop_max`.)
2. A heap is **not sorted**. `print(h)` looks almost sorted and misleads you. Only `h[0]` is certain.
3. With `(3, node)` and equal numbers, Python compares the nodes and crashes. Put a counter in between: `(3, next(counter), node)`.
:::

## The k best ones

*The 3 largest out of a million.* Sorting: n log n. Better: a small heap with only 3 places. In it sit the best 3 so far, and at the top the **weakest** of them, the one who has to go next.

```python
def k_largest(a, k):
    h = []
    for x in a:
        if len(h) < k: heapq.heappush(h, x)
        elif x > h[0]: heapq.heapreplace(h, x)         # better than the weakest: swap
    return sorted(h, reverse=True)

print(k_largest([4, 9, 1, 7, 9, 3, 8], 3), heapq.nlargest(3, [4, 9, 1, 7, 9, 3, 8]))
```
```out
[9, 9, 8] [9, 9, 8]
```

O(n log k), and only k places in memory. It works even if the numbers never stop coming. Strange at first, but logical: **for the k largest you need a heap with the smallest at the top.**

## Merging many sorted lists

k conveyor belts, each one sorted. At the front of each belt lies one number. The smallest of these k is next. Who knows the smallest? The heap.

```python
def merge_all(lists):
    h = [(a[0], i, 0) for i, a in enumerate(lists) if a]; heapq.heapify(h); out = []
    while h:
        x, i, j = heapq.heappop(h); out.append(x)
        if j + 1 < len(lists[i]): heapq.heappush(h, (lists[i][j + 1], i, j + 1))
    return out

print(merge_all([[1, 4, 9], [2, 3], [], [0, 10]]), list(heapq.merge([1, 4, 9], [2, 3], [0, 10])))
```
```out
[0, 1, 2, 3, 4, 9, 10] [0, 1, 2, 3, 4, 9, 10]
```

This is how files are sorted that are larger than memory.

## The middle one, always

*Numbers keep arriving. After each one: what's the median?* Two heaps, leaning against each other: on the left the smaller half (largest at the top), on the right the larger half (smallest at the top). The middle is always right at the top.

```python
class Median:
    def __init__(self): self.low, self.high = [], []   # low with minus signs
    def add(self, x):
        heapq.heappush(self.low, -heapq.heappushpop(self.high, x))
        if len(self.low) > len(self.high) + 1: heapq.heappush(self.high, -heapq.heappop(self.low))
    def value(self):
        return -self.low[0] if len(self.low) > len(self.high) else (self.high[0] - self.low[0]) / 2

m = Median(); out = []
for x in (5, 2, 9, 1, 7): m.add(x); out.append(m.value())
print(out)
```
```out
[5, 3.5, 5, 3.5, 5]
```

## Planning tasks

*Tasks A, A, A, B, B, B. Between two equal ones there must be at least 2 steps' rest. How long does it take at least?* Always take the most frequent one that's allowed right now:

```python
from collections import Counter, deque

def schedule(tasks, rest):
    ready, resting, time, plan = [(-n, t) for t, n in Counter(tasks).items()], deque(), 0, ""
    heapq.heapify(ready)
    while ready or resting:
        if resting and resting[0][0] <= time: heapq.heappush(ready, resting.popleft()[1])
        if ready:
            n, t = heapq.heappop(ready); plan += t
            if n + 1: resting.append((time + rest + 1, (n + 1, t)))
        else: plan += "."
        time += 1
    return plan

print(schedule("AAABBB", 2), schedule("AAAB", 2))
```
```out
AB.AB.AB AB.A..A
```

Operating systems, delivery services and robots plan like this: a heap for "ready", a queue for "still resting".

::: job In the interview
Key words: **"the k largest / smallest / most frequent / nearest"**, **"always the cheapest next"**, **"median of a stream"**. And in chapter 63 the heap is the motor of Dijkstra.

| Problem | Idea |
|---|---|
| 703 / 215 Kth Largest | heap with k places |
| 347 Top K Frequent Elements | Counter + heap |
| 973 K Closest Points | the same with distance |
| 1046 Last Stone Weight | heap with minus signs |
| 23 Merge k Sorted Lists | k at the front |
| 621 Task Scheduler | ready + resting |
| 295 Find Median from Data Stream | two heaps |
| 253 Meeting Rooms II | heap of end times (chapter 58) |
| 502 IPO | affordable ones into the heap |
| 378 Kth Smallest in Sorted Matrix | merge, or search the answer |
:::

::: can I can …
- [ ] calculate the children and the parent of place i
- [ ] explain climbing up and sinking down
- [ ] say why a *min* heap finds the *largest* ones
- [ ] build the two heaps for the median
:::

::: quiz
Q: Is `[1, 5, 2, 9, 6, 3]` a heap?
A: Yes. 1 ≤ 5 and 2; 5 ≤ 9 and 6; 2 ≤ 3. It doesn't have to be sorted.
Q: Why does `heapify` cost only O(n) and not O(n log n)?
A: Most nodes sit at the bottom and hardly sink at all. Only the few at the top have a long way. Added up, that's at most 2n steps.
Q: You need the smallest *and* want to delete arbitrary elements. What do you do?
A: Mark the deleted ones in a set and throw them away only when they reach the top ("lazy deletion"). Or `SortedList`.
Q: How do you sort with a heap?
A: `heapify`, then pop n times: n · log n. This is heap sort.
:::
