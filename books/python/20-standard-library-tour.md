# A walk through the standard library
> "Batteries included": the tools that are already in the box.

::: story The locked cupboard
Behind the stall stands an old cupboard that nobody opens. One quiet afternoon Meera finds the key. Inside: a scale, a second kettle, a counter that clicks, a stamp with the date.

"We *had* a scale?" she says. "I have been guessing the sugar for two months!"

Every Python programmer has had this moment.
:::

You do not need to know everything by heart. You need to know **that it exists**. So walk through once and look into every drawer.

## collections: better boxes

```python
from collections import Counter, defaultdict, deque
print(Counter("mississippi").most_common(2))
d = deque([1, 2, 3], maxlen=3)              # a queue that is fast at both ends
d.append(4); print(d)                       # the oldest one fell out
d.appendleft(0); print(d[0], d[-1])
```
```out
[('i', 4), ('s', 4)]
deque([2, 3, 4], maxlen=3)
0 3
```

## itertools: building blocks for loops

```python
import itertools as it
print(list(it.combinations("ABC", 2)))              # pairs, order does not matter
print(len(list(it.permutations("ABCD"))))           # all orders of 4 things: 4·3·2·1
print(list(it.product([0, 1], repeat=2)))           # all combinations of switches
print(list(it.accumulate([3, 1, 4, 1])))            # running total
print(list(it.pairwise([1, 4, 9, 16])))             # neighbours
print([(k, len(list(g))) for k, g in it.groupby("aaabcc")])     # runs of equal things
print(list(it.chain([1, 2], [3])), list(it.islice(it.count(10, 5), 3)))
```
```out
[('A', 'B'), ('A', 'C'), ('B', 'C')]
24
[(0, 0), (0, 1), (1, 0), (1, 1)]
[3, 4, 8, 9]
[(1, 4), (4, 9), (9, 16)]
[('a', 3), ('b', 1), ('c', 2)]
[1, 2, 3] [10, 15, 20]
```

`groupby` groups only *neighbours*. Sort first if you want all equal ones together.

## functools: tools for tools

```python
from functools import cache, partial, reduce

@cache                                   # remember every answer: chapter 25
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(90))
half = partial(round, ndigits=1)
print(half(3.14159), reduce(lambda a, b: a * b, [2, 3, 7]))
```
```out
2880067194370816120
3.1 42
```

Without `@cache`, `fib(90)` would need longer than your life. One line. That is the door to dynamic programming (chapter 65).

## heapq and bisect: small giants

```python
import heapq, bisect
waiting = [7, 3, 9]
heapq.heapify(waiting)                       # the smallest is always at position 0
heapq.heappush(waiting, 1)
print(heapq.heappop(waiting), heapq.heappop(waiting))
print(heapq.nlargest(2, [5, 1, 8, 3]))
times = [10, 20, 30, 40]                     # must be sorted
print(bisect.bisect_left(times, 25))         # where does 25 belong? binary search
bisect.insort(times, 25); print(times)
```
```out
1 3
[8, 5]
2
[10, 20, 25, 30, 40]
```

Both get their own chapters: 54 and 51.

## random, statistics, time

```python
import random, statistics, time
rng = random.Random(1)                       # with a seed: the same "chance" every time
print(rng.randint(1, 6), rng.choice(["chai", "coffee"]), rng.sample(range(100), 3))
cards = list("ABCDE"); rng.shuffle(cards); print(cards)
waits = [4, 5, 5, 6, 30]
print(statistics.mean(waits), statistics.median(waits))
start = time.perf_counter()                  # the right clock for measuring
sum(range(1000))
print(time.perf_counter() - start < 1)
```
```out
2 chai [32, 15, 63]
['A', 'B', 'C', 'E', 'D']
10 5
True
```

Mean 10, median 5. One slow customer spoils the mean. The median does not care. Remember this when somebody shows you an average.

::: warn Not for passwords
`random` can be predicted. For passwords and keys use `secrets.token_hex(16)`.
:::

## The map of the box

| Drawer | For |
|---|---|
| `math`, `cmath`, `fractions`, `decimal` | calculating exactly |
| `pathlib`, `shutil`, `tempfile`, `os` | files and folders |
| `json`, `csv`, `tomllib`, `sqlite3` | storing data |
| `datetime`, `zoneinfo`, `calendar` | time (chapter 30) |
| `re`, `string`, `textwrap`, `unicodedata` | text (chapter 29) |
| `dataclasses`, `enum`, `typing`, `abc` | building your own types (chapters 21 to 23) |
| `contextlib`, `functools`, `operator` | tools for tools |
| `logging`, `argparse`, `unittest`, `pdb` | grown-up programs (27, 28) |
| `threading`, `multiprocessing`, `asyncio`, `concurrent.futures`, `subprocess` | several things at once (32) |
| `urllib`, `http`, `socket`, `email` | network |
| `hashlib`, `hmac`, `secrets` | security |
| `timeit`, `cProfile`, `tracemalloc` | finding slow and greedy places (33) |

## How to find a tool in ten seconds

```python
print([name for name in dir(str) if name.startswith("is")][:5])     # what can a string do?
print(str.isalnum.__doc__.splitlines()[0])
```
```out
['isalnum', 'isalpha', 'isascii', 'isdecimal', 'isdigit']
Return True if the string is an alpha-numeric string, False otherwise.
```

`dir(x)` lists what x can do. `help(x)` explains it. The official pages, [docs.python.org](https://docs.python.org/3/library/), are good: read the first paragraph and the examples.

::: job In the interview
You may use `Counter`, `deque`, `heapq` and `bisect` in most coding interviews. It shows that you know the language. But be ready for *"and how does it work inside?"* That is the job of the second half of this book.
:::

::: try The one-week habit
Each day, open one drawer of the table above, read its page for ten minutes and write a five-line program. After three weeks you will know more of Python's box than most people who use it at work.
:::

::: can I can…
- name a tool for counting, for a fast queue and for the smallest element
- make all pairs or all orders without writing loops
- explain the difference between mean and median
- find out what an object can do with dir and help
:::

::: quiz
Q: Which tool gives all pairs of a list, each pair once?
A: itertools.combinations(a, 2)
Q: What is special about deque compared with list?
A: Adding and removing is fast at both ends.
Q: What must be true before you use bisect on a list?
A: It must be sorted.
Q: Why give random a seed?
A: Then the same "random" numbers come every time, and a test can be repeated.
Q: Salaries: 20, 20, 20, 20, 1000. Which number describes the normal person better, mean or median?
A: The median, 20. The mean is 216.
:::
