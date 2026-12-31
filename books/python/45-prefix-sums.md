# Prefix sums: the kilometre stones
> Add up once. Afterwards every "from here to there" costs just one subtraction.

::: story How far is it from Agra to Jhansi?
Along the railway line stand kilometre stones, counted from Delhi: Mathura 141, Agra 195, Gwalior 313, Jhansi 410. How far from Agra to Jhansi? Nobody measures the rails. 410 − 195 = **215**.

The stones don't say how long a section is. They say how far it is **from the start**. That's the whole trick.
:::

```python
from itertools import accumulate

tea = [5, 3, 8, 2, 7, 4]                               # cups per hour
stone = [0, *accumulate(tea)]                          # stone[i] = the sum of the first i
print(stone)

def cups(i, j): return stone[j] - stone[i]             # hours i to j-1, like a slice
print(cups(1, 4), sum(tea[1:4]), cups(0, 6))
```
```out
[0, 5, 8, 16, 18, 25, 29]
13 13 29
```

```array
5 3 8 2 7 4 | 1,2,3
0 5 8 16 18 25 29 | 1,4
```

The leading **0** is worth gold: with it, "from the beginning" is no special case. Building: O(n). Each question afterwards: **O(1)**. With a million questions that's the difference between a second and an hour.

## The magic pair: prefix sum + dict

*How many pieces add up to exactly k?* The numbers may be **negative**, so the sliding window doesn't work.

A piece from i to j has the sum `stone[j] - stone[i]`. This should be k. So when I stand at stone j, I'm looking for an earlier stone with `stone[j] - k`. How many of these were there? That's Two Sum from chapter 42 again!

```python
from collections import Counter

def pieces_with_sum(a, k):
    seen, now, count = Counter({0: 1}), 0, 0           # the stone at the start counts too
    for x in a:
        now += x
        count += seen[now - k]
        seen[now] += 1
    return count

print(pieces_with_sum([1, 2, 3, -3, 3], 3))
```
```out
5
```

Count by hand: `[1,2]`, `[3]`, `[3,-3,3]`, the last `[3]`, and `[1,2,3,-3]`. Five. O(n), although there are n²/2 pieces.

**The same idea in three other costumes:**

| Question | Write down at every stone |
|---|---|
| piece whose sum is divisible by k | the remainder `now % k` (same remainder twice = found) |
| longest piece with as many 0s as 1s | count 0 as −1; *first* place of every sum |
| a sum of 0 somewhere? | set of all sums so far |

```python
def longest_balanced(bits):
    first, now, best = {0: -1}, 0, 0
    for i, b in enumerate(bits):
        now += 1 if b else -1
        if now in first: best = max(best, i - first[now])
        else: first[now] = i                           # only the FIRST place: makes it longest
    return best

print(longest_balanced([0, 1, 1, 0, 1, 1, 1, 0]))
```
```out
4
```

## In two dimensions

A photo with a million pixels. *How bright is this rectangle altogether?* Here too there are stones: `S[r][c]` = sum of everything above and to the left.

```python
def stones2d(g):
    R, C = len(g), len(g[0]); S = [[0] * (C + 1) for _ in range(R + 1)]
    for r in range(R):
        for c in range(C):
            S[r + 1][c + 1] = g[r][c] + S[r][c + 1] + S[r + 1][c] - S[r][c]
    return S

def box(S, r1, c1, r2, c2):                            # r2, c2 not included
    return S[r2][c2] - S[r1][c2] - S[r2][c1] + S[r1][c1]

g = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(box(stones2d(g), 1, 1, 3, 3), 5 + 6 + 8 + 9)
```
```out
28 28
```

Take the big one, take away the strip above and the strip on the left. Now the corner has been taken away **twice**, so add it back once. The first digital cameras that found faces did it like this: thousands of rectangles per picture, four look-ups each.

## The other way round: difference array

*In 5,000 bookings, each adds a number of passengers from station a to station b. How full is the train at each station?* Don't change every station. Write down only **where it changes**: + at the start, − after the end. Add up once at the end.

```python
def how_full(stations, bookings):
    change = [0] * (stations + 1)
    for a, b, people in bookings:                      # get on at a, still there at b
        change[a] += people; change[b + 1] -= people
    return list(accumulate(change))[:stations]

print(how_full(5, [(0, 2, 10), (1, 3, 5), (4, 4, 7)]))
```
```out
[10, 15, 15, 5, 7]
```

Prefix sum and difference are opposites, like adding and subtracting: sum up the changes, and you get the state.

## Products instead of sums

*For each place: the product of all the others, without dividing.* From the left up to me × from the right up to me:

```python
def all_others(a):
    out, p = [1] * len(a), 1
    for i in range(len(a)): out[i] = p; p *= a[i]              # everything on the left
    p = 1
    for i in reversed(range(len(a))): out[i] *= p; p *= a[i]   # times everything on the right
    return out

print(all_others([1, 2, 3, 4]), all_others([2, 0, 5]))
```
```out
[24, 12, 8, 6] [0, 10, 0]
```

With division it would be easier. But then a zero in the list would ruin everything.

::: warn When the numbers change
Prefix sums are for data that **stays as it is**. If a single number in front changes, all the stones behind it are wrong. If numbers change *and* sums are asked for again and again, you need a Fenwick tree or a segment tree (chapter 68): both O(log n).
:::

::: job Problems for practice
| Problem | Idea |
|---|---|
| 303 Range Sum Query, 304 in 2D | stones |
| 560 Subarray Sum Equals K | stones + Counter |
| 525 Contiguous Array | first place of every sum |
| 974 Subarray Sums Divisible by K, 523 | remainders |
| 238 Product of Array Except Self | from the left × from the right |
| 1109 Corporate Flight Bookings, 1094 Car Pooling | difference array |
| 724 Find Pivot Index | left sum = total − left sum − me |
:::

::: can I can …
- [ ] explain the kilometre stones and the leading 0
- [ ] solve "pieces with sum k" with a dict and say why the window fails
- [ ] calculate the sum of a rectangle with four look-ups
- [ ] use a difference array for many "from a to b" changes
:::

::: quiz
Q: `stone = [0, 5, 8, 16]`. What is the sum of the second and third number?
A: 16 − 5 = 11.
Q: Why does `seen` start with `{0: 1}`?
A: Because of the stone at the very start. Without it, pieces that begin with the first number would be missed.
Q: Why do you save only the first place in `longest_balanced`?
A: The earlier the start, the longer the piece.
Q: One million sum questions, and between them numbers keep changing. Prefix sums?
A: No, every change would cost O(n). Fenwick tree or segment tree.
:::
