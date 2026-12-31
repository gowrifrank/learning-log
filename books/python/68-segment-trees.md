# Segment tree and Fenwick tree: sums that move
> The sum of any piece, although the numbers keep changing. Both in a few steps instead of a million.

::: story The cash box
Every day Raju writes down what he earned. His question is always the same kind: "How much was it from day 12 to day 80?" For that Meera has running totals (chapter 45): one subtraction, done.

But then: "Oh, day 14 was wrong. It was 50 more." Now **all** the running totals from day 14 on are wrong. And tomorrow he finds the next mistake.

Meera needs something in between: not a total for everything, not single days, but **groups of groups**.
:::

| | Change a number | Sum of a piece |
|---|---|---|
| plain list | **1** | n |
| running totals | n | **1** |
| segment tree / Fenwick | log n | log n |

With a million numbers, log n = 20. Never the best in a column, but never bad.

## The segment tree: a knockout tournament

Below stand the numbers. Above each pair, their sum. Above that, the sum of the sums … At the top, everything.

```tree
26 10 16 3 7 5 11 | 10,5
```

For the sum of positions 0–4 of `[1, 2, 3, 4, 5, …]`, you don't need five numbers but only two boxes: the 10 (positions 0–3) and the 5.

Stored in a single list: the box `i` has the children `2i` and `2i + 1` (as in the heap, chapter 54). The numbers themselves start at place n.

```python
class Segments:
    def __init__(self, a, join=lambda x, y: x + y, empty=0):
        self.n, self.join, self.empty = len(a), join, empty
        self.t = [empty] * self.n + list(a)
        for i in range(self.n - 1, 0, -1): self.t[i] = join(self.t[2 * i], self.t[2 * i + 1])
    def set(self, i, x):
        i += self.n; self.t[i] = x
        while i > 1: i //= 2; self.t[i] = self.join(self.t[2 * i], self.t[2 * i + 1])
    def ask(self, l, r):                                       # from l up to, but not including r
        left, right = self.empty, self.empty; l += self.n; r += self.n
        while l < r:
            if l & 1: left = self.join(left, self.t[l]); l += 1
            if r & 1: r -= 1; right = self.join(self.t[r], right)
            l //= 2; r //= 2
        return self.join(left, right)

s = Segments([1, 2, 3, 4, 5, 6, 2, 3])
print(s.t[1:8], s.ask(0, 5), s.ask(2, 7))
s.set(2, 10); print(s.ask(0, 5), s.ask(3, 8))
```
```out
[26, 10, 16, 3, 7, 11, 5] 15 20
22 20
```

`set` runs from the leaf up to the top: log n boxes. In `ask`, a left and a right finger climb up. If a finger stands on a right-hand child (odd), its parent would contain too much: so take this box alone and step inwards.

**The great thing:** it can do more than sums. Any `join` where brackets don't matter: `min`, `max`, greatest common divisor, matrices …

```python
low = Segments([5, 3, 8, 1, 9, 2], min, float("inf"))
print(low.ask(0, 3), low.ask(2, 6)); low.set(3, 7); print(low.ask(2, 5))
```
```out
3 1
7
```

## The Fenwick tree: only half as much, very short

If you only need sums, there's something even nicer (Peter Fenwick, 1994). Box `i` contains the sum of the last *lowest 1 of i* numbers (chapter 59: `i & -i`).

| Box | Binary | Lowest 1 | Contains positions |
|---|---|---|---|
| 1 | 0001 | 1 | 1 |
| 2 | 0010 | 2 | 1–2 |
| 3 | 0011 | 1 | 3 |
| 4 | 0100 | 4 | 1–4 |
| 5 | 0101 | 1 | 5 |
| 6 | 0110 | 2 | 5–6 |
| 7 | 0111 | 1 | 7 |
| 8 | 1000 | 8 | 1–8 |

The sum of the first 7: box 7 (position 7) + box 6 (5–6) + box 4 (1–4). Each time, take away the lowest 1: 0111 → 0110 → 0100 → 0.

```python
class Fenwick:
    def __init__(self, n): self.t = [0] * (n + 1)
    def add(self, i, x):                                       # positions count from 1
        while i < len(self.t): self.t[i] += x; i += i & -i
    def first(self, i):                                        # the sum of positions 1..i
        s = 0
        while i: s += self.t[i]; i -= i & -i
        return s
    def between(self, l, r): return self.first(r) - self.first(l - 1)

f = Fenwick(8)
for i, x in enumerate([1, 2, 3, 4, 5, 6, 2, 3], 1): f.add(i, x)
print(f.first(7), f.between(3, 7)); f.add(3, 7); print(f.first(5))
```
```out
23 20
22
```

Two loops of one line each. That's why it's so popular in competitions.

::: warn Never `add(0, …)`
0 has no lowest 1: `0 & -0 = 0`. The loop never ends. That's why a Fenwick tree counts from 1.
:::

## Counting inversions

*How many pairs stand the wrong way round?* (A measure of how unsorted a list is.) Go from left to right and ask each time: how many **larger** ones have I already seen?

```python
def inversions(a):
    place = {x: i for i, x in enumerate(sorted(set(a)), 1)}    # large numbers → 1, 2, 3 … (compression)
    f, bad = Fenwick(len(place)), 0
    for seen, x in enumerate(a):
        bad += seen - f.first(place[x]); f.add(place[x], 1)
    return bad

print(inversions([2, 4, 1, 3, 5]), inversions([5, 4, 3, 2, 1]), inversions([10**9, -7, 10**9]))
```
```out
3 10 1
```

The trick **compression** is worth its weight in gold: if only the order counts, replace giant numbers by their ranks. (With merge sort from chapter 44 it works, too.)

## How much does it bring?

```python
import random, time
random.seed(1); n = 100_000; a = [random.randrange(100) for _ in range(n)]; s = Segments(a)
def test(f):
    t = time.perf_counter(); f(); return time.perf_counter() - t
def with_tree():
    for _ in range(300): s.set(random.randrange(n), 5); s.ask(1000, 90_000)
def with_list():
    for _ in range(300): a[random.randrange(n)] = 5; sum(a[1000:90_000])
slow, quick = test(with_list), test(with_tree)
print("the tree is more than 20 times faster:", slow > 20 * quick)
```
```out
the tree is more than 20 times faster: True
```

## Changing whole pieces: lazy

*"Add 5 to **all** days from 100 to 90,000."* Changing every number would be n steps. Idea: write "+5 for everybody below me" on the few large boxes, and pass it down only when somebody looks further below. That's **lazy propagation**, like a boss who only passes on a message when they're asked.

For sums with a change of whole pieces but only *single* values asked, there's a shortcut: keep a **difference** list (chapter 45) in a Fenwick tree. `add(l, +5)`, `add(r + 1, −5)`, and the value at i is `first(i)`.

```python
d = Fenwick(10)
def add_all(l, r, x): d.add(l, x); d.add(r + 1, -x)
add_all(2, 6, 5); add_all(4, 9, 1)
print([d.first(i) for i in range(1, 10)])
```
```out
[0, 5, 5, 6, 6, 6, 1, 1, 1]
```

## What do I take when?

| Situation | Take |
|---|---|
| numbers never change, sums | running totals |
| numbers never change, min / max | sparse table (chapter 70) |
| changes at the end only, everything asked once | difference list |
| changes and sums mixed | **Fenwick** |
| changes and min / max / other | **segment tree** |
| change whole pieces and ask for whole pieces | lazy segment tree |

::: job In the interview
Rarely asked, but it impresses. Often it's enough to say: "With a Fenwick tree both would be log n," and explain the idea.

| Problem | Idea |
|---|---|
| 307 Range Sum Query – Mutable | exactly this |
| 315 Count of Smaller Numbers After Self | inversions, from the right |
| 493 Reverse Pairs | Fenwick or merge sort |
| 327 Count of Range Sum | running totals + Fenwick |
| 308 Range Sum Query 2D – Mutable | Fenwick inside a Fenwick |
| 2407 Longest Increasing Subsequence II | segment tree with max |
| 732 My Calendar III | changing pieces |
:::

::: can I can …
- [ ] say what running totals can't do
- [ ] draw a segment tree for 8 numbers and mark the boxes for a question
- [ ] write the Fenwick tree by heart
- [ ] explain compression
:::

::: quiz
Q: How many boxes does a segment tree need for n numbers?
A: 2n: n for the numbers, n − 1 above them (box 0 stays empty).
Q: Which boxes does `first(6)` add up in the Fenwick tree?
A: 6 (positions 5–6), then 6 − 2 = 4 (positions 1–4). Two boxes.
Q: Why can't you ask a Fenwick tree for the minimum of any piece?
A: `between` subtracts two sums. With a minimum there's no "taking away": from the minimum of the first 10 and of the first 4 you can't get the minimum of 5–10.
Q: The values go up to 10⁹, but there are only 50,000 of them. How large must the Fenwick tree be?
A: 50,000: replace every value by its rank.
:::
