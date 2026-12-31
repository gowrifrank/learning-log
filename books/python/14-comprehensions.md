# Comprehensions: a list in one breath
> Say what you want, not how to collect it.

::: story The shortest order in the world
A school class arrives, thirty children. Uncle Raju could ask each one. Instead the teacher says one sentence: *"A small milk for every child who has not had breakfast."*

*What* (a small milk), *for whom* (every child), *condition* (no breakfast). One breath.
:::

You know the pattern COLLECT from chapter 8:

```python
temps = [31, 28, 35, 40, 26]
hot = []
for t in temps:
    if t > 30:
        hot.append(t * 9 / 5 + 32)
print(hot)
```
```out
[87.8, 95.0, 104.0]
```

The same as a **comprehension**:

```python
hot = [t * 9 / 5 + 32 for t in temps if t > 30]
print(hot)
```
```out
[87.8, 95.0, 104.0]
```

```svg
<svg viewBox="0 0 660 130" width="620" xmlns="http://www.w3.org/2000/svg" fill="none">
<g font-family="Ubuntu Mono, monospace" font-size="24" font-weight="700"><text x="20" y="48" fill="#fff">[</text><text x="40" y="48" fill="#76b900">t * 9 / 5 + 32</text><text x="230" y="48" fill="#38d5e8">for t in temps</text><text x="420" y="48" fill="#ffc53d">if t &gt; 30</text><text x="545" y="48" fill="#fff">]</text></g>
<g stroke-width="2"><path d="M40 60h168" stroke="#76b900"/><path d="M230 60h168" stroke="#38d5e8"/><path d="M420 60h110" stroke="#ffc53d"/></g>
<g font-size="15" text-anchor="middle"><text x="124" y="84" fill="#b6e34b">3. WHAT goes in</text><text x="314" y="84" fill="#38d5e8">1. for each one</text><text x="475" y="84" fill="#ffc53d">2. only if</text></g></svg>
```

Read it in the order 1, 2, 3: "for each t in temps, if t is over 30, take t converted to Fahrenheit."

## The two ifs

They stand in different places and do different jobs. This is the point where most people stumble:

```python
print([t for t in temps if t > 30])                        # at the END: a filter, some disappear
print(["hot" if t > 30 else "ok" for t in temps])          # at the FRONT with else: a choice, all stay
```
```out
[31, 35, 40]
['hot', 'ok', 'hot', 'hot', 'ok']
```

| | At the end: `… if cond]` | At the front: `[a if cond else b …` |
|---|---|---|
| Job | who may come in? | what does he get? |
| `else` | not allowed | required |
| Length of the result | may be shorter | always the same |

## Dictionaries and sets, too

```python
words = ["chai", "milk", "coffee", "chai"]
print({w: len(w) for w in words})                    # a dictionary: key: value
print(sorted({len(w) for w in words}))               # a set: no doubles
prices = {"chai": 12, "coffee": 20, "milk": 15}
print({p: name for name, p in prices.items()})       # turn it round: value -> key
print({n: p + 2 for n, p in prices.items() if p < 18})
```
```out
{'chai': 4, 'milk': 4, 'coffee': 6}
[4, 6]
{12: 'chai', 20: 'coffee', 15: 'milk'}
{'chai': 14, 'milk': 17}
```

## Two loops

```python
rows = [[1, 2, 3], [4, 5, 6]]
print([x for row in rows for x in row])              # flatten: read the fors from left to right
print([[row[c] for row in rows] for c in range(3)])  # turn the table by 90 degrees
print([list(col) for col in zip(*rows)])             # the same with zip: a classic
print([(a, b) for a in range(1, 4) for b in range(a, 4) if a + b == 4])
```
```out
[1, 2, 3, 4, 5, 6]
[[1, 4], [2, 5], [3, 6]]
[[1, 4], [2, 5], [3, 6]]
[(1, 3), (2, 2)]
```

`zip(*rows)` hands the rows to zip side by side, and zip gives back the columns.

## Round brackets: do not store, just stream

```python
total = sum(n * n for n in range(1_000_000))              # no list is ever built
print(total)
print(any(t > 39 for t in temps), all(t > 20 for t in temps))
import sys
print(sys.getsizeof([n for n in range(100_000)]) > 1000 * sys.getsizeof(n for n in range(100_000)))
```
```out
333332833333500000
True True
True
```

That is a **generator expression** (chapter 24). When you only need the sum, the maximum or a yes/no, leave out the square brackets. `any` and `all` even stop as soon as the answer is clear.

## When not to use it

::: warn One breath, not a speech
```py
result = [f(x, y) for x in a if x > 0 for y in b[x] if y not in seen and g(y) != x]
```
If you must read it twice, write a normal loop. And never use a comprehension only for its side effects, like `[print(x) for x in a]`: it builds a useless list of `None`.
:::

::: key Rule of thumb
One `for` and one `if`: comprehension. Two `for`: maybe. More: a loop with good names.
:::

::: fun New in Python 3.15
You may now unpack inside a comprehension: `[*row for row in rows]` flattens a table. Older versions answer with a SyntaxError ([what is new](https://docs.python.org/3/whatsnew/3.15.html)).
:::

::: try Rewrite five loops
Look for five loops with `append` in your old programs. Rewrite each as a comprehension. Then decide honestly for each one: is it easier to read now?
:::

::: can I can…
- turn a collect loop into a comprehension and back
- say which `if` filters and which one chooses
- build a dictionary with a comprehension
- decide when a normal loop is better
:::

::: quiz
Q: Write the squares of all even numbers from 1 to 10.
A: [n * n for n in range(1, 11) if n % 2 == 0]
Q: Replace negative numbers in a by 0 and keep the length.
A: [x if x > 0 else 0 for x in a], or [max(x, 0) for x in a]
Q: What does {w[0]: w for w in ["tea", "toast", "milk"]} give?
A: {"t": "toast", "m": "milk"}: the second t replaces the first.
Q: Why is sum(x for x in a) better than sum([x for x in a])?
A: It does not build a list in memory first.
:::
