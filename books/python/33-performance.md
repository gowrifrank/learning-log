# Making it fast
> Measure first. Then think. Then change one thing. Then measure again.

::: story The wrong repair
The queue at the stall is too long. Bittu knows why at once: "The gas is too weak!" They buy a stronger burner for 900 rupees. The queue stays the same.

Then Meera stands beside it for an hour with a stopwatch. Boiling: 4 seconds per glass. Pouring: 2. Looking for change: **21**.

A box with coins, already sorted, for 30 rupees. The queue is gone.
:::

## Step 1: measure

For one small thing:

```sh
python -m timeit -s "a = list(range(100_000)); s = set(a)" "99_999 in a"
python -m timeit -s "a = list(range(100_000)); s = set(a)" "99_999 in s"
```
```out
in the list     314 µs
in the set      0.012 µs      about 26,000 times faster
```

For a whole program, a **profiler**. It tells you who has the time:

```sh
python -m cProfile -s cumtime shop.py | head -20
```

| Column | Meaning |
|---|---|
| `ncalls` | how often it was called |
| `tottime` | time in the function itself |
| `cumtime` | with everything that it called |

cProfile notes *every* call and therefore slows the program down. A **sampling** profiler only looks in from time to time and hardly disturbs: `py-spy` as an extra package, and since Python 3.15 one is [built in](https://docs.python.org/3/whatsnew/3.15.html) under the name Tachyon.

For memory: `tracemalloc`, or `memray` for a nice picture.

::: warn Measure honestly
Measure several times and take the **smallest** value: disturbances only ever make it slower. Measure with the real amount of data. And measure *before* the change too, otherwise you have nothing to compare with.
:::

## Step 2: a better idea beats a better computer

This is the big lever, and the reason for the second half of the book. Real numbers from one PC, for 100,000 items:

| Slow idea | Time | Good idea | Time |
|---|---|---|---|
| `insert(0, x)` into a list, each time | 592 ms | `deque.appendleft` | 2.1 ms |
| `pop(0)` from a list, each time | 492 ms | `deque.popleft` | 2.4 ms |
| `x in list` | 314 µs each | `x in set` | 0.012 µs each |
| bubble sort, only 4,000 numbers | 337 ms | `sorted` | 0.27 ms |

```python
def pairs_slow(a, goal):                      # every pair: n * n / 2 steps
    n, steps = len(a), 0
    for i in range(n):
        for j in range(i + 1, n):
            steps += 1
            if a[i] + a[j] == goal: return True, steps
    return False, steps

def pairs_fast(a, goal):                      # remember what I have seen: n steps
    seen, steps = set(), 0
    for x in a:
        steps += 1
        if goal - x in seen: return True, steps
        seen.add(x)
    return False, steps

a = list(range(0, 4000, 2))
print(pairs_slow(a, 1), pairs_fast(a, 1))
```
```out
(False, 1999000) (False, 2000)
```

Two million steps against two thousand. No compiler in the world can make up for that.

## Step 3: let C do the loop

Every loop that runs *inside* a built-in function runs in C.

| Instead of | Write |
|---|---|
| a loop with `total += x` | `sum(a)` |
| a loop with `if x > best` | `max(a)` |
| `s = s + part` in a loop | `"".join(parts)` |
| a loop with `append` | a comprehension |
| a loop over a million numbers | NumPy (next chapter) |

The sum of the squares of a million numbers, on the same PC:

```bars
Python loop | 14.8 | 14.8 ms
NumPy (x*x).sum() | 1.57 | 1.6 ms
NumPy x @ x | 0.08 | 0.08 ms
```

The last one is almost 190 times faster than the loop: the processor takes several numbers at once, needs no second array for the squares, and the library behind it may use several cores.

## Step 4: do not do it twice

`@functools.cache` for pure functions. Take calculations that never change **out** of the loop. Load the big file once, not once per customer.

```python
from functools import cache
calls = 0
@cache
def price(drink):
    global calls; calls += 1               # imagine: a slow question to a server
    return {"chai": 12, "milk": 15}[drink]
print(sum(price(d) for d in ["chai", "milk", "chai"] * 1000), "rupees,", calls, "questions")
```
```out
39000 rupees, 2 questions
```

## Step 5: bigger tools

| Tool | When |
|---|---|
| **Numba** `@njit` | numeric loops over arrays: becomes machine code, one line |
| **Polars**, **DuckDB** | large tables, uses all cores by itself |
| **C++ or Rust** with nanobind, PyO3 | the one hot function (chapter 37) |
| **PyTorch, JAX, Warp** | much equal work: the graphics card |

## Memory

Sometimes a program is slow because it eats too much. Generators instead of lists (chapter 24), `__slots__`, NumPy with a small type (`float32` instead of `float64` is half), reading large files in pieces.

```formula
first right  →  then readable  →  then fast (only where the profiler points)
```

::: fun The most quoted sentence
Donald Knuth wrote in 1974: *"premature optimization is the root of all evil."* Hardly anybody quotes the rest: that we should *not pass up our opportunities in that critical 3 %*. So: leave 97 % alone, but find the 3 %.
:::

::: job In the interview
**"This function is too slow. What do you do?"** The answer they want to hear is an order, not a trick: measure with real data → find the hot place → better algorithm or data structure → built-in or NumPy → only then other languages or more machines → measure again.
:::

::: can I can…
- measure a line with timeit and a program with cProfile
- name three slow habits and their cure
- say why a better algorithm comes before a faster language
:::

::: quiz
Q: What is the first step when a program is slow?
A: Measure where the time goes.
Q: Why take the smallest of several measurements?
A: Disturbances only make it slower. The smallest value is closest to the truth.
Q: Why is "".join(parts) better than s = s + part in a loop?
A: Text cannot be changed, so each + may copy everything written so far. join looks once at the total length and copies once.
Q: tottime is small, cumtime is large. What does that tell you?
A: The function itself is quick, but it calls something slow.
:::
