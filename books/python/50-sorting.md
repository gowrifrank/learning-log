# Sorting: making order, six ways
> Python can do it in one word. You'll learn here how that word thinks.

::: story The school photo
Thirty children should stand in a row from small to tall. Bilal: "Always swap two neighbours who stand the wrong way round. Again and again until it fits." Meera: "Two groups. Each one sorts itself. Then the groups go together like a zip."

Bilal's way takes 435 comparisons with 30 children in the worst case. Meera's takes about 120. With a million children: half a trillion against 20 million.
:::

## What you use every day

```python
kids = [("Asha", 11, 142), ("Bilal", 10, 142), ("Chen", 11, 137), ("Devi", 10, 150)]
print([k[0] for k in sorted(kids, key=lambda k: k[2])])                 # by height
print([k[0] for k in sorted(kids, key=lambda k: (k[1], -k[2]))])        # by age, then the tall ones first
print([k[0] for k in sorted(kids, key=lambda k: k[2], reverse=True)])
```
```out
['Chen', 'Asha', 'Bilal', 'Devi']
['Devi', 'Bilal', 'Asha', 'Chen']
['Devi', 'Asha', 'Bilal', 'Chen']
```

`sorted()` makes a new list, `.sort()` sorts in place. Python's method is called **Timsort** (since 3.11 with the better "Powersort" merge order): O(n log n), and **stable**: whoever is equal keeps their old order. Asha comes before Bilal, because she stood before him. So you can sort one after the other: first by name, then by age, and within the age the names are still in order.

## The simple ones: O(n²)

```python
def insertion(a):
    a = a[:]
    for i in range(1, len(a)):
        x, j = a[i], i
        while j and a[j - 1] > x: a[j] = a[j - 1]; j -= 1      # make room
        a[j] = x
    return a

def selection(a):
    a = a[:]
    for i in range(len(a)):
        m = min(range(i, len(a)), key=a.__getitem__)           # the smallest of the rest
        a[i], a[m] = a[m], a[i]
    return a

def bubble(a):
    a = a[:]
    for end in range(len(a), 1, -1):
        swapped = False
        for i in range(end - 1):
            if a[i] > a[i + 1]: a[i], a[i + 1] = a[i + 1], a[i]; swapped = True
        if not swapped: break                                  # already in order
    return a

t = [5, 2, 9, 1, 5, 6]
print(insertion(t), selection(t) == bubble(t) == sorted(t))
```
```out
[1, 2, 5, 5, 6, 9] True
```

**Insertion** is how you sort playing cards in your hand. For small or almost sorted lists it's really the fastest. That's why Timsort uses it inside for short pieces. Measured: bubble with 2,000 numbers 81 ms, with 4,000 numbers 337 ms. Twice as many, four times as long: O(n²), exactly as chapter 39 said.

## Merge sort: divide, sort, zip

The plan behind it has a name of its own: **divide and conquer**.

```python
def merge_sort(a):
    if len(a) < 2: return a
    m = len(a) // 2
    l, r = merge_sort(a[:m]), merge_sort(a[m:])                # assume it already works!
    out, i, j = [], 0, 0
    while i < len(l) and j < len(r):
        if l[i] <= r[j]: out.append(l[i]); i += 1              # <= keeps it stable
        else: out.append(r[j]); j += 1
    return out + l[i:] + r[j:]

print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
```
```out
[3, 9, 10, 27, 38, 43, 82]
```

```flow
38 27 43 3 9 82 10 | one list
38 27 43 · 3 9 82 10 | cut in half
27 38 43 · 3 9 10 82 | each half sorts itself
3 9 10 27 38 43 82 | zip together
```

Halving works log₂ n times. On every level, all n numbers are zipped once. So **n · log n**. Always, even in the worst case. It costs O(n) extra space.

It can do something else, too: count on the side how many pairs are the wrong way round (**inversions**). When a number from the right is taken, it passes everyone who's still waiting on the left:

```python
def inversions(a):
    if len(a) < 2: return a, 0
    m = len(a) // 2
    (l, x), (r, y) = inversions(a[:m]), inversions(a[m:])
    out, i, n = [], 0, x + y
    for v in r:
        while i < len(l) and l[i] <= v: out.append(l[i]); i += 1
        out.append(v); n += len(l) - i
    return out + l[i:], n

print(inversions([2, 4, 1, 3, 5])[1])
```
```out
3
```

## Quick sort: small ones left, large ones right

Pick one number, the **pivot**. Everyone smaller to the left, everyone larger to the right. The pivot now stands in its final place. Do the same left and right.

```python
import random

def quick(a, lo=0, hi=None):
    hi = len(a) - 1 if hi is None else hi
    if lo >= hi: return a
    p = a[random.randint(lo, hi)]; i, now, j = lo, lo, hi      # small | equal | not looked at | large
    while now <= j:
        if a[now] < p: a[i], a[now] = a[now], a[i]; i += 1; now += 1
        elif a[now] > p: a[now], a[j] = a[j], a[now]; j -= 1
        else: now += 1
    quick(a, lo, i - 1); quick(a, j + 1, hi)
    return a

print(quick([3, 7, 3, 1, 9, 3, 2]))
```
```out
[1, 2, 3, 3, 3, 7, 9]
```

On average O(n log n), in place, very fast. In the worst case (always the smallest one as pivot) O(n²). That's why the pivot is chosen **at random**: then no opponent can build a list that's bad for it. The three areas are Dijkstra's "Dutch flag": sorting three colours in one go (problem 75).

**Quickselect:** if you only want the k-th largest, look at **one** side only. n + n/2 + n/4 + … = 2n: **O(n)** on average!

```python
def kth_smallest(a, k):                                        # k = 0: the smallest
    p = random.choice(a)
    small, same = [x for x in a if x < p], a.count(p)
    if k < len(small): return kth_smallest(small, k)
    if k < len(small) + same: return p
    return kth_smallest([x for x in a if x > p], k - len(small) - same)

print(kth_smallest([7, 10, 4, 3, 20, 15], 2))
```
```out
7
```

## Faster than n log n?

If you only **compare**, no. Reason: n things can stand in n! orders. Every comparison answers yes or no, so it halves the possibilities at best. You need log₂(n!) ≈ n log n questions. Proven for all time.

But you don't have to compare! With ages from 0 to 120, simply count:

```python
def counting(a, top):
    n = [0] * (top + 1)
    for x in a: n[x] += 1
    return [x for x in range(top + 1) for _ in range(n[x])]

def radix(a):
    for d in range(len(str(max(a)))):                          # units, tens, hundreds ...
        box = [[] for _ in range(10)]
        for x in a: box[x // 10 ** d % 10].append(x)           # stable!
        a = [x for b in box for x in b]
    return a

print(counting([3, 1, 2, 3, 0], 3), radix([170, 45, 75, 90, 802, 24, 2, 66]))
```
```out
[0, 1, 2, 3, 3] [2, 24, 45, 66, 75, 90, 170, 802]
```

## The table for the wall

| Method | Best | Average | Worst | Space | Stable |
|---|---|---|---|---|---|
| Insertion | O(n) | O(n²) | O(n²) | O(1) | yes |
| Selection | O(n²) | O(n²) | O(n²) | O(1) | no |
| Bubble | O(n) | O(n²) | O(n²) | O(1) | yes |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) | yes |
| Quick | O(n log n) | O(n log n) | O(n²) | O(log n) | no |
| Heap (chapter 54) | O(n log n) | O(n log n) | O(n log n) | O(1) | no |
| Timsort (Python) | O(n) | O(n log n) | O(n log n) | O(n) | yes |
| Counting | O(n + k) | O(n + k) | O(n + k) | O(k) | yes, if built for it |

::: tip When you compare in a strange way
"Join numbers so that the largest number comes out: [3, 30, 34] → 34330." There's no simple key. Is 3 before 30? Compare "330" with "303". For this there's `cmp_to_key`:

```python
from functools import cmp_to_key
better = cmp_to_key(lambda a, b: -1 if a + b > b + a else 1)
print("".join(sorted(map(str, [3, 30, 34, 5, 9]), key=better)))
```
```out
9534330
```
:::

::: job In the interview
Often sorting is only the **preparation**: afterwards two pointers, intervals, greedy or binary search become easy. Always say: *"Sorting costs n log n. Is that allowed?"*

| Problem | Idea |
|---|---|
| 912 Sort an Array | write merge or quick sort yourself |
| 75 Sort Colors | Dutch flag |
| 215 Kth Largest Element | quickselect or heap |
| 148 Sort List | merge sort for linked lists |
| 179 Largest Number | `cmp_to_key` |
| 493 Reverse Pairs, 315 | count while merging |
| 164 Maximum Gap | buckets |
| 1122 Relative Sort Array | counting |
:::

::: can I can …
- use `key=` with several criteria
- explain "stable" with an example
- write merge sort from memory
- say why quick sort picks its pivot at random
- explain why comparing can't be faster than n log n
:::

::: quiz
Q: The list is almost sorted. Which simple method is good now?
A: Insertion: each number moves only a little. Nearly O(n).
Q: What's the difference between `a.sort()` and `sorted(a)`?
A: `a.sort()` changes the list and returns `None`. `sorted(a)` makes a new one.
Q: A million numbers, wanted: the 10 largest. Sort?
A: Not necessary. A heap with 10 places (chapter 54) or quickselect.
Q: Why must radix sort use a stable method for each digit?
A: Otherwise sorting by tens would destroy the order of the units.
:::
