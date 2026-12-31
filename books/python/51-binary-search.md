# Binary search: guess my number
> With 20 questions you can find one number among a million.

::: story Higher or lower?
"I'm thinking of a number from 1 to 100." Bittu asks: "1? 2? 3?" Meera asks: "50?" Too low. "75?" Too high. "62?" Each question throws away **half**. After 7 questions at the latest she has it.

100 → 50 → 25 → 13 → 7 → 4 → 2 → 1.
:::

| Things | Questions at most |
|---|---|
| 100 | 7 |
| 1,000 | 10 |
| 1,000,000 | 20 |
| all atoms in the visible universe (10⁸⁰) | 266 |

The condition: the thing must be **sorted**. More precisely, and this is the secret of the chapter: there must be a question whose answers are first all "no" and then all "yes".

## The basic form

```python
def find(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x: return mid
        if a[mid] < x: lo = mid + 1                    # mid is out, too
        else: hi = mid - 1
    return -1

a = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(find(a, 23), find(a, 24))
```
```out
5 -1
```

```array
2 5 8 12 16 23 38 56 72 91 | 4 | lo=0 hi=9
2 5 8 12 16 23 38 56 72 91 | 7 | lo=5 hi=9
2 5 8 12 16 23 38 56 72 91 | 5 | lo=5 hi=6
```

::: warn The most famous small bug
The idea is from 1946. The first version without a bug was published in 1962. Three places go wrong: `<=` or `<`, `mid + 1` or `mid`, and what to return at the end. So learn **one** pattern really well, the next one.
:::

## The pattern for everything: where does "yes" begin?

`no no no no YES YES YES`: find the first yes.

```python
def first_yes(lo, hi, ok):
    """the smallest x in lo..hi with ok(x). Everything before it says no, everything after it yes. hi = "nobody says yes" """
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid): hi = mid                           # mid could be the one: keep it
        else: lo = mid + 1                             # mid certainly isn't
    return lo

a = [1, 3, 3, 3, 7, 9]
left = first_yes(0, len(a), lambda i: a[i] >= 3)       # the first 3
right = first_yes(0, len(a), lambda i: a[i] > 3)       # just after the last 3
print(left, right, "so there are", right - left)
```
```out
1 4 so there are 3
```

Python has these two built in: `bisect_left` and `bisect_right`.

```python
from bisect import bisect_left, bisect_right, insort

print(bisect_left(a, 3), bisect_right(a, 3), bisect_left(a, 8))
marks = [35, 50, 60, 75]; grade = lambda p: "FDCBA"[bisect_right(marks, p)]
print([grade(p) for p in (20, 50, 74, 75, 99)])
insort(a, 5); print(a)
```
```out
1 4 5
['F', 'C', 'B', 'A', 'A']
[1, 3, 3, 3, 5, 7, 9]
```

`insort` finds the place in O(log n). But moving up is still O(n): don't be fooled.

## Searching for the answer

Now it gets really powerful. There's no list at all. You search **the answer itself**.

*Koko eats bananas. Piles: 3, 6, 7, 11. She has 8 hours. In each hour she takes one pile and eats at most k bananas. What's the smallest k?*

If k = 4 is enough, then 5, 6, 7 … are enough, too. `no no no YES YES YES`!

```python
from math import ceil

def koko(piles, hours):
    return first_yes(1, max(piles), lambda k: sum(ceil(p / k) for p in piles) <= hours)

def ship(weights, days):
    """the smallest ship that carries everything in this many days, in this order"""
    def ok(cap):
        d, load = 1, 0
        for w in weights:
            if load + w > cap: d, load = d + 1, 0
            load += w
        return d <= days
    return first_yes(max(weights), sum(weights), ok)

print(koko([3, 6, 7, 11], 8), ship([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5))
```
```out
4 15
```

The key words: **"the smallest … so that it's enough"** or **"make the largest one as small as possible"**. Checking whether a *given* answer is enough is almost always easy. And binary search does the rest.

`git bisect` works the same way: 1,000 commits, somewhere in there the bug got in. First everything is fine, from then on everything is broken. Ten tests, found.

## The turned list

`[4, 5, 6, 7, 0, 1, 2]`: sorted, but cut somewhere and swapped. Trick: at `mid`, **one half is always properly sorted**. Is x in there? If so, go in. If not, take the other one.

```python
def find_turned(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x: return mid
        if a[lo] <= a[mid]:                            # the left half is sorted
            if a[lo] <= x < a[mid]: hi = mid - 1
            else: lo = mid + 1
        else:                                          # the right half is sorted
            if a[mid] < x <= a[hi]: lo = mid + 1
            else: hi = mid - 1
    return -1

print([find_turned([4, 5, 6, 7, 0, 1, 2], x) for x in (0, 5, 3)])
```
```out
[4, 1, -1]
```

## Peaks and roots

A mountain in a list that isn't sorted at all? Stand somewhere and go **uphill**. There's certainly a peak in this direction. So even here, half can be thrown away. And with decimal numbers, simply halve 60 times:

```python
def peak(a): return first_yes(0, len(a) - 1, lambda i: a[i] > a[i + 1])
def root(x):
    lo, hi = 0.0, max(1.0, x)
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if mid * mid > x else (mid, hi)
    return lo

print(peak([1, 2, 1, 3, 5, 6, 4]), round(root(2), 10))
```
```out
5 1.4142135624
```

::: job Problems for practice
| Problem | Idea |
|---|---|
| 704 Binary Search, 35 Search Insert Position | basic form, `bisect_left` |
| 34 Find First and Last Position | first yes, twice |
| 278 First Bad Version | first yes |
| 875 Koko Eating Bananas, 1011 Ship Packages | search the answer |
| 410 Split Array Largest Sum | the same as the ship (called hard!) |
| 33 / 81 / 153 Rotated Sorted Array | one half is sorted |
| 162 Find Peak Element | go uphill |
| 74 Search a 2D Matrix | think of it as one long list |
| 981 Time Based Key-Value Store | `bisect` over times |
| 4 Median of Two Sorted Arrays | search the cut (hard) |
:::

::: can I can …
- [ ] write `first_yes` from memory
- [ ] find the no-no-yes-yes question in a problem
- [ ] explain "search the answer" with Koko
- [ ] say when `insort` is slow anyway
:::

::: quiz
Q: How many questions for 1,000 sorted names?
A: 10, because 2¹⁰ = 1,024.
Q: In `first_yes`, why `hi = mid` and not `mid - 1`?
A: Because mid said yes and could be the first one itself. It must not be thrown out.
Q: What does `bisect_left(a, x) == len(a)` tell you?
A: All the numbers are smaller than x.
Q: "Split the books among 4 people so that the thickest pile is as thin as possible." What are you searching?
A: The thickness of the thickest pile. Checking: does a given limit need at most 4 people? From some limit on, always yes.
:::
