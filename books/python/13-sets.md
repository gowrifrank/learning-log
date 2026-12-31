# Sets: each one only once
> A bag that refuses doubles and answers "is it in there?" at once.

::: story The stamp book
Meera collects station stamps. Chennai, Madurai, Trichy, Chennai again.

"The second Chennai changes nothing," she says. "I *have* Chennai."

Her friend Farid collects too. They put their books side by side. "Which ones do we both have? Which ones do only you have? How many together?"

Three questions, and Pixel already smiles. If a snake made of blocks can smile.
:::

```python
stamps = {"Chennai", "Madurai", "Trichy", "Chennai"}
print(len(stamps), "Madurai" in stamps)
stamps.add("Salem")
stamps.add("Salem")                 # no effect, no error
stamps.discard("Goa")               # remove if there (remove() would shout)
print(sorted(stamps))
```
```out
3 True
['Chennai', 'Madurai', 'Salem', 'Trichy']
```

A **set** is like a dictionary with only keys. Three rules:

1. every element **once**,
2. **no order**: there is no `stamps[0]`,
3. elements must be unchangeable (texts, numbers, tuples).

::: warn The empty set
`{}` is an empty *dictionary*. An empty set is `set()`. And `{"tea"}` is a set with one word, while `set("tea")` is a set of the letters t, e, a.
:::

## Comparing two collections

```svg
<svg viewBox="0 0 640 170" width="600" xmlns="http://www.w3.org/2000/svg" fill="none">
<circle cx="250" cy="85" r="74" fill="#76b90033" stroke="#76b900" stroke-width="2.5"/><circle cx="350" cy="85" r="74" fill="#38d5e833" stroke="#38d5e8" stroke-width="2.5"/>
<g font-size="15" text-anchor="middle" fill="#fff"><text x="215" y="80">Trichy</text><text x="215" y="102">Salem</text><text x="300" y="80">Chennai</text><text x="300" y="102">Madurai</text><text x="385" y="90">Goa</text></g>
<g font-size="15" font-weight="700"><text x="96" y="40" fill="#b6e34b">Meera</text><text x="440" y="40" fill="#38d5e8">Farid</text></g></svg>
```

```python
meera = {"Chennai", "Madurai", "Trichy", "Salem"}
farid = {"Chennai", "Madurai", "Goa"}
print("both     ", sorted(meera & farid))
print("together ", sorted(meera | farid))
print("only me  ", sorted(meera - farid))
print("only one ", sorted(meera ^ farid))
print({"Chennai"} <= meera, meera.isdisjoint({"Delhi"}))      # is it a part of? nothing in common?
```
```out
both      ['Chennai', 'Madurai']
together  ['Chennai', 'Goa', 'Madurai', 'Salem', 'Trichy']
only me   ['Salem', 'Trichy']
only one  ['Goa', 'Salem', 'Trichy']
True True
```

| Sign | Name | Say |
|---|---|---|
| `&` | intersection | in both |
| `\|` | union | in at least one |
| `-` | difference | in the first, not in the second |
| `^` | symmetric difference | in exactly one |
| `<=` | subset | everything of the left is in the right |

## Why sets make programs fast

`x in my_list` walks along the whole queue and looks into every face. `x in my_set` calculates the drawer and looks once.

```python
import time
n = 100_000
as_list, as_set = list(range(n)), set(range(n))
start = time.perf_counter()
for _ in range(100): (n - 1) in as_list
t_list = time.perf_counter() - start
start = time.perf_counter()
for _ in range(100): (n - 1) in as_set
t_set = time.perf_counter() - start
print("the set is more than 1000 times faster:", t_list > 1000 * t_set)
```
```out
the set is more than 1000 times faster: True
```

::: key The one-second repair
When a program is slow, look for `if x in some_list` inside a loop. Turn the list into a set *before* the loop. Often that is the whole repair.
:::

## Three patterns

```python
def first_repeat(items):                     # 1. seen before?
    seen = set()
    for x in items:
        if x in seen:
            return x
        seen.add(x)
    return None

print(first_repeat([4, 7, 1, 7, 4]))

tickets = ["B2", "A1", "B2", "C9", "A1"]
print(len(tickets) != len(set(tickets)))     # 2. are there doubles at all?
print(list(dict.fromkeys(tickets)))          # 3. remove doubles, KEEP the order
```
```out
7
True
['B2', 'A1', 'C9']
```

`list(set(tickets))` would remove the doubles too, but the order would be lost.

## A longer example: the longest row of days

On which longest run of days in a row did the stall open? The days come in any order: 100, 4, 200, 1, 3, 2. Sorting works. With a set you do not even need to sort:

```python
def longest_run(days):
    days = set(days)
    best = 0
    for d in days:
        if d - 1 not in days:                # only begin at the START of a run
            length = 1
            while d + length in days:
                length += 1
            best = max(best, length)
    return best

print(longest_run([100, 4, 200, 1, 3, 2]))
```
```out
4
```

The `if` is the clever part. Day 3 is skipped because day 2 exists, somebody else will count it. So every day is touched only about twice, although there is a loop in a loop.

::: job In the interview
**"Set or list?"** Ask three questions: Do doubles matter? Does the order matter? Do I ask "is it in there?" often? Doubles no, order no, questions many: set. A `frozenset` is the sealed version; it can be a dictionary key or live inside another set.
:::

::: can I can…
- say what a set does with doubles and with order
- find common and different elements in one line
- replace a slow `in list` by a fast `in set`
- find the first repeated element
:::

::: quiz
Q: What is len(set("banana"))?
A: 3: b, a, n.
Q: Which letters are in "station" but not in "train"?
A: set("station") - set("train") gives {"s", "o"}.
Q: Why does s[0] not work with a set?
A: A set has no order, so there is no first element.
Q: You remove doubles with set() and the order is wrong. What do you do?
A: Use list(dict.fromkeys(items)), which keeps the first appearance of each.
:::
