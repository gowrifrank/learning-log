# Iterators and generators: one at a time, please
> How to walk through a billion things with a tiny memory.

::: story The endless train
A goods train rolls through the station. It does not stop, and nobody knows how many wagons will come.

"Count them," says Uncle Raju.

Bittu wants to wait until the whole train stands on the platform. "It is longer than the platform!" laughs Meera. "You don't need the whole train. You need **the next wagon**. Look, count, forget. Look, count, forget."
:::

## What a for loop really does

```python
cups = ["chai", "milk", "soda"]
walker = iter(cups)              # give me somebody who walks through
print(next(walker), next(walker), next(walker))
try:
    next(walker)
except StopIteration:
    print("StopIteration: that was all")
```
```out
chai milk soda
StopIteration: that was all
```

Every `for` loop does exactly this: `iter()` once, `next()` until `StopIteration`. Two words to keep apart:

| | | Example |
|---|---|---|
| **iterable** | something you *can* walk through | list, dict, text, file, range |
| **iterator** | the walker, who knows where he is | `iter(list)`, an open file, `zip`, `enumerate` |

The walker walks **once**, forward only. After that he is used up:

```python
pairs = zip([1, 2], "ab")
print(list(pairs), list(pairs))
```
```out
[(1, 'a'), (2, 'b')] []
```

This empty second list has cost many people an evening.

## yield: a function that can pause

```python
def countdown(n):
    print("  (start)")
    while n > 0:
        yield n                   # hand out one value and fall asleep HERE
        n -= 1
    print("  (end)")

c = countdown(2)
print("nothing has run yet")
print(next(c))
print(next(c))
print(list(c))
```
```out
nothing has run yet
  (start)
2
1
  (end)
[]
```

`return` closes the shop. `yield` puts up the sign *"back in a moment"*: all local variables stay as they are, and at the next `next()` it goes on exactly there. A function with `yield` is a **generator**.

## Why this is so useful

```python
import sys
all_at_once = [x * x for x in range(1_000_000)]
one_by_one = (x * x for x in range(1_000_000))
print(f"{sys.getsizeof(all_at_once):,} bytes, {sys.getsizeof(one_by_one)} bytes")
print(sum(one_by_one) == sum(all_at_once))
```
```out
8,448,728 bytes, 200 bytes
True
```

Eight megabytes against a few hundred bytes (and the list does not even count the numbers themselves).

Endless is allowed, too:

```python
from itertools import islice, takewhile
def fibonacci():
    a, b = 0, 1
    while True:                          # never ends, and that is fine
        yield a
        a, b = b, a + b

print(list(islice(fibonacci(), 10)))
print(max(takewhile(lambda x: x < 1000, fibonacci())))
```
```out
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
987
```

## The assembly line

Generators can be put behind each other. Each station takes one piece, works on it, hands it on:

```python
from pathlib import Path
Path("log.txt").write_text("10:01 sale 24\n10:02 note hello\n10:05 sale 12\n10:09 sale 40\n")

def lines(path):
    with open(path) as f:
        for line in f:
            yield line.strip()

def sales(rows):
    for row in rows:
        clock, kind, rest = row.split(maxsplit=2)
        if kind == "sale":
            yield clock, int(rest)

big = (s for s in sales(lines("log.txt")) if s[1] > 20)
print(list(big))
```
```out
[('10:01', 24), ('10:09', 40)]
```

```flow
lines | reads one row
sales | cuts and filters
big | only above 20
list | pulls at the end
```

Nothing runs until somebody **pulls** at the end. Then one row travels through all stations before the next one is read. The file could have 100 GB, the memory stays tiny. Data pipelines for training robots and language models work just like this.

## yield from: hand over the microphone

```python
def flat(x):
    for item in x:
        if isinstance(item, list):
            yield from flat(item)        # everything that the smaller one has to say
        else:
            yield item
print(list(flat([1, [2, [3, 4]], [[5]]])))
```
```out
[1, 2, 3, 4, 5]
```

## Your own iterable class

```python
class Timetable:
    def __init__(self, first, last, step):
        self.first, self.last, self.step = first, last, step
    def __iter__(self):                         # the easy way: write it as a generator
        t = self.first
        while t <= self.last:
            yield f"{t // 60:02}:{t % 60:02}"
            t += self.step

day = Timetable(6 * 60, 7 * 60, 20)
print(list(day), "and again:", len(list(day)))
```
```out
['06:00', '06:20', '06:40', '07:00'] and again: 4
```

Because `__iter__` makes a **new** walker each time, you may loop over `day` as often as you like.

::: warn Three traps
1. A generator is empty after one pass. If you need it twice, make a list.
2. An error inside appears only when somebody pulls, perhaps far away from the cause.
3. `len(generator)` does not exist. Nobody knows how many wagons will come.
:::

::: job In the interview
**"Read a file of 50 GB with 8 GB of memory: how?"** Line by line, with a generator. **"Difference between a list comprehension and a generator expression?"** `[…]` builds everything now, `(…)` hands out one at a time. **"When is the list better?"** When you need it several times, need `len` or an index, or when it is small.
:::

::: can I can…
- say what a for loop does with iter and next
- write a generator with yield
- build a small pipeline from two generators
- explain why zip(...) is empty the second time
:::

::: quiz
Q: What is the difference between return and yield?
A: return ends the function. yield hands out a value, sleeps, and goes on there later.
Q: You call countdown(5), and nothing is printed. Why?
A: Calling only makes the generator. It runs at the first next().
Q: What memory does sum(x*x for x in range(10**9)) need?
A: Almost none: one number at a time (but it does need time).
Q: Why can you loop over a list twice, but not over a file object?
A: The list gives a new iterator each time. The file is itself the iterator and stands at the end.
:::
