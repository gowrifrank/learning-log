# Arrays: a row of numbered boxes
> The simplest thing in computing, and the start of half of all problems.

::: story The luggage lockers
At the station there is a row of lockers, all equally wide. Locker 0 stands at 3 metres, every locker is half a metre wide. Where is locker 40? Bittu starts walking and counts. Meera calculates: 3 + 40 × 0.5 = **23 metres**, and goes straight there.

The same goes for locker 4,000. One calculation, no counting.
:::

That's an **array**: boxes of the same size, side by side in memory. The address of box `i` is `start + i × width`. That's why `a[i]` is O(1), no matter how long the row is.

```array
12 7 30 15 9 | 2 | i=2
```

## What costs what

| I want to … | Python | Cost | Why |
|---|---|---|---|
| look at box i | `a[i]` | O(1) | one calculation |
| change box i | `a[i] = x` | O(1) | same |
| add at the end | `a.append(x)` | O(1) amortised | there is usually room |
| remove at the end | `a.pop()` | O(1) | nobody has to move |
| insert at the front | `a.insert(0, x)` | O(n) | **all** move by one |
| remove in the middle | `a.pop(i)` | O(n) | all behind it close up |
| search | `x in a` | O(n) | go through |

## Why append is cheap although the row is full

Python rents a few boxes in advance. When they're used up, it takes a larger row and moves everything over. Let's watch it:

```python
import sys
a, size = [], sys.getsizeof([])
for i in range(1, 40):
    a.append(i)
    if sys.getsizeof(a) != size:
        size = sys.getsizeof(a)
        print(f"at length {i:2}: moved into a house with {(size - 56) // 8} boxes")
```
```out
at length  1: moved into a house with 4 boxes
at length  5: moved into a house with 8 boxes
at length  9: moved into a house with 16 boxes
at length 17: moved into a house with 24 boxes
at length 25: moved into a house with 32 boxes
at length 33: moved into a house with 40 boxes
```

Between two moves lots of appends cost nothing at all. The bigger the house, the rarer the move. Counted together: how many boxes get carried over in total for n appends?

```python
def carried(n):
    """Grow by one eighth plus a little, as CPython does it (roughly)."""
    room, moved = 0, 0
    for length in range(n):
        if length == room:
            moved += length
            room = length + (length >> 3) + 6
    return moved

for n in (1_000, 10_000, 100_000, 1_000_000): print(f"{n:>9,}: {carried(n) / n:.1f} moves per append")
```
```out
    1,000: 7.0 moves per append
   10,000: 7.8 moves per append
  100,000: 8.4 moves per append
1,000,000: 8.9 moves per append
```

The number per append stays about the same, however long the list gets: that's what **O(1) amortised** means. If the house grew by only *one* box each time, every append would move everything, and n appends would be O(n²).

## Tool 1: write and read at different speeds

"Move all zeros to the end, without a second list." The trick with **two fingers**: one reads, one writes.

```python
def zeros_to_the_end(a):
    write = 0
    for read in range(len(a)):
        if a[read] != 0:
            a[write], a[read] = a[read], a[write]
            write += 1
    return a

print(zeros_to_the_end([0, 5, 0, 3, 12]))
```
```out
[5, 3, 12, 0, 0]
```

```array
0 5 0 3 12 | 1 | write=0 read=1
5 0 0 3 12 | 3 | write=1 read=3
5 3 0 0 12 | 4 | write=2 read=4
5 3 12 0 0 | 0,1,2 | write=3
```

The write finger always stands behind the good part. The same shape solves: *remove duplicates from a sorted list*, *delete all x*, *sort by even and odd*. O(n) time, O(1) space.

## Tool 2: turn, turn, turn

"Shift the row by k to the right": `[1 2 3 4 5 6 7]`, k = 3 → `[5 6 7 1 2 3 4]`. Without extra space:

```python
def rotate(a, k):
    def flip(i, j):
        while i < j:
            a[i], a[j] = a[j], a[i]; i += 1; j -= 1
    n = len(a); k %= n                       # shifting by n changes nothing
    flip(0, n - 1); flip(0, k - 1); flip(k, n - 1)
    return a

print(rotate([1, 2, 3, 4, 5, 6, 7], 3))
```
```out
[5, 6, 7, 1, 2, 3, 4]
```

```array
1 2 3 4 5 6 7 | | start
7 6 5 4 3 2 1 | 0,1,2,3,4,5,6 | all turned
5 6 7 4 3 2 1 | 0,1,2 | first 3 turned
5 6 7 1 2 3 4 | 3,4,5,6 | rest turned
```

In normal Python life you write `a[-k:] + a[:-k]`. In the interview they want to see both.

## Tool 3: remember the best so far

"Buy a sack of tea on one day, sell it on a later one. What's the best profit?" The slow way compares all pairs of days. The fast way walks once and remembers only **the cheapest day so far**:

```python
def best_profit(prices):
    cheapest, best = float("inf"), 0
    for p in prices:
        best = max(best, p - cheapest)       # sell today?
        cheapest = min(cheapest, p)          # or was today the best day to buy?
    return best

print(best_profit([70, 10, 50, 30, 60, 40]), best_profit([9, 7, 4]))
```
```out
50 0
```

::: key The question behind a lot of O(n) solutions
*"When I stand here, what do I need to know about everything behind me?"* If one or two numbers are enough, one pass is enough.
:::

## Tool 4: two dimensions

A table is a list of lists. `g[row][column]`: first down, then across.

```python
g = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]

print([list(r) for r in zip(*g)])                     # rows become columns
print([list(r) for r in zip(*g[::-1])])               # turned 90 degrees clockwise
print([g[i][i] for i in range(3)])                    # the diagonal

def spiral(g):
    out = []
    while g:
        out += g[0]                                   # peel off the top row
        g = [list(r) for r in zip(*g[1:])][::-1]      # turn the rest to the left
    return out
print(spiral(g))
```
```out
[[1, 4, 7], [2, 5, 8], [3, 6, 9]]
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
[1, 5, 9]
[1, 2, 3, 6, 9, 8, 7, 4, 5]
```

::: warn The copy trap, one last time
`g = [[0] * 3] * 3` creates **one** row and points to it three times (chapter 12). Correct: `[[0] * 3 for _ in range(3)]`.
:::

## The favourite puzzle: product of all others

`[2, 3, 4, 5]` → for each place the product of all *others*: `[60, 40, 30, 24]`. Without division (a zero would spoil it), in O(n):

```python
def others(a):
    out, left = [], 1
    for x in a:                              # everything to the left of me
        out.append(left); left *= x
    right = 1
    for i in range(len(a) - 1, -1, -1):      # times everything to the right of me
        out[i] *= right; right *= a[i]
    return out

print(others([2, 3, 4, 5]), others([2, 0, 4]))
```
```out
[60, 40, 30, 24] [0, 8, 0]
```

Once from the left, once from the right. This "two walks" idea comes back in many hard problems (*Trapping Rain Water*, *Candy*).

::: fun Why the computer loves arrays
The processor never fetches a single number from memory, but always a neighbourhood of 64 bytes at once. With an array the next numbers are therefore already there. With a chain of loosely scattered nodes (chapter 48) every step is a new journey. On paper both are O(n), in reality the array often wins by ten times and more.
:::

::: job Problems for practice
| Problem (LeetCode) | Idea |
|---|---|
| 121 Best Time to Buy and Sell Stock | cheapest so far |
| 283 Move Zeroes, 26 Remove Duplicates | read and write finger |
| 238 Product of Array Except Self | from the left, from the right |
| 189 Rotate Array | turn three times |
| 48 Rotate Image, 54 Spiral Matrix | walk through a grid without mistakes |
| 169 Majority Element | voting: +1 for the same, −1 for others |
| 41 First Missing Positive (hard) | put every number into "its" box |
:::

::: can I can …
- [ ] explain why `a[1000000]` is as fast as `a[0]`
- [ ] say what amortised means, with the moving house
- [ ] solve "zeros to the end" with two fingers
- [ ] turn a grid by 90 degrees
- [ ] ask the question "what do I need to know about everything behind me?"
:::

::: quiz
Q: Why is `insert(0, x)` slow and `append(x)` fast?
A: At the front, all others have to move one box on. At the end there's usually an empty box.
Q: `rotate(a, 10)` with 7 items. What does `k %= n` do?
A: It turns 10 into 3. Shifting by 7 gives the same row again.
Q: Which single number does `best_profit` remember about the past?
A: The cheapest price so far (and the best result).
Q: What does `list(zip(*g))` do?
A: It swaps rows and columns of a grid.
Q: The voting trick (Majority Element): the counter falls to 0. What then?
A: The next number becomes the new candidate. The one with more than half of all votes can't be voted out for good.
:::
