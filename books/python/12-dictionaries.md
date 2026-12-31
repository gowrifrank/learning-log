# Dictionaries: ask by name
> The most powerful box in Python. If you master one thing in this part, take this.

::: story The credit book
Regular customers pay at the end of the month. Uncle Raju has a thick book, and on each page one line per glass: *Asha 12, Bilal 12, Asha 20, Chen 12, Asha 12 …* When Asha wants to pay, he goes through all pages with his finger. Seven minutes.

Meera takes a new book. One page for each **name**. On it, one number that grows.

"How much does Asha owe?" She opens the page *Asha*. One second. With ten customers or with ten thousand: one second.
:::

A **dictionary** keeps pairs: a **key** (the name on the page) and a **value** (what stands there).

```python
owes = {"Asha": 44, "Bilal": 12, "Chen": 12}
print(owes["Asha"])            # look up by name, not by position
owes["Devi"] = 20              # a new page
owes["Bilal"] += 12            # change a value
del owes["Chen"]               # tear out a page
print(owes, len(owes))
print("Asha" in owes, 44 in owes)      # "in" looks at the KEYS
```
```out
44
{'Asha': 44, 'Bilal': 24, 'Devi': 20} 3
True False
```

## When the page does not exist

```python
try:
    owes["Zoya"]
except KeyError as problem:
    print("KeyError:", problem)
print(owes.get("Zoya"), owes.get("Zoya", 0))        # polite: None, or your own default
```
```out
KeyError: 'Zoya'
None 0
```

| You want | Write |
|---|---|
| I am sure it exists; if not, shout | `d[key]` |
| maybe it exists | `d.get(key, default)` |
| is it there? | `key in d` |
| take it out and use it | `d.pop(key, default)` |

## Walking through

```python
for name in owes:                      # the keys
    print(name, end=" ")
print()
for name, amount in owes.items():      # both: the loop you will use most
    print(f"{name:<6} {amount:>4}")
print("all together", sum(owes.values()), "| most:", max(owes, key=owes.get))
```
```out
Asha Bilal Devi
Asha     44
Bilal    24
Devi     20
all together 88 | most: Asha
```

`max(owes, key=owes.get)` reads: "of all names, the one with the largest page". Since Python 3.7 a dictionary also remembers the order in which the keys came in.

## Pattern 1: counting

```python
orders = ["chai", "coffee", "chai", "milk", "chai", "coffee"]
count = {}
for drink in orders:
    count[drink] = count.get(drink, 0) + 1      # the old number, or 0 if this is the first one, plus 1
print(count)
```
```out
{'chai': 3, 'coffee': 2, 'milk': 1}
```

*Read it from the right:* get the old count (or 0), add 1, write it on the page.

| Round | drink | page before | page after |
|---|---|---|---|
| 1 | chai | does not exist → 0 | 1 |
| 2 | coffee | does not exist → 0 | 1 |
| 3 | chai | 1 | 2 |
| … | | | |

There is a ready tool, and it can do more:

```python
from collections import Counter
c = Counter(orders)
print(c, c["tea"])                 # a missing key counts as 0
print(c.most_common(1))
print(Counter("listen") == Counter("silent"))       # same letters? an anagram!
```
```out
Counter({'chai': 3, 'coffee': 2, 'milk': 1}) 0
[('chai', 3)]
True
```

## Pattern 2: grouping

"All customers who drink the same thing." The value is now a *list*:

```python
from collections import defaultdict
wants = [("Asha", "chai"), ("Bilal", "coffee"), ("Chen", "chai"), ("Devi", "milk")]
groups = defaultdict(list)                 # a new page starts as an empty list
for person, drink in wants:
    groups[drink].append(person)
print(dict(groups))
```
```out
{'chai': ['Asha', 'Chen'], 'coffee': ['Bilal'], 'milk': ['Devi']}
```

Without `defaultdict`: `groups.setdefault(drink, []).append(person)`.

## Pattern 3: have I seen the partner?

Which two prices make exactly 50? In chapter 9 we tried all pairs. Now with a memory:

```python
def pair_for(prices, target):
    seen = {}                                 # price -> position
    for i, price in enumerate(prices):
        partner = target - price              # who would fit to me?
        if partner in seen:                   # was he here already?
            return seen[partner], i
        seen[price] = i                       # no: write myself down
    return None

print(pair_for([20, 35, 10, 30, 15], 50))
```
```out
(0, 3)
```

One walk instead of all pairs. This is *Two Sum*, the most famous beginner question of all interviews. The idea "do not search, remember" will come back a hundred times.

## Why is it so fast?

Python calculates a number from the key, its **hash**, and the number says directly in which drawer to look. No searching. Chapter 42 builds such a chest of drawers. For now remember two results:

- Looking up, adding and deleting take the same short time, no matter how large the dictionary is.
- Keys must be things that cannot change: texts, numbers, tuples. A list as key gives *TypeError: unhashable type: 'list'*.

## Dictionaries in dictionaries

Data from the internet nearly always looks like this:

```python
menu = {"chai": {"price": 12, "sizes": ["small", "big"]},
        "coffee": {"price": 20, "sizes": ["big"]}}
print(menu["chai"]["sizes"][1], menu["coffee"]["price"])
menu["chai"]["price"] += 1
print({name: info["price"] for name, info in menu.items()})
defaults, mine = {"sugar": 1, "milk": True}, {"sugar": 3}
print(defaults | mine)                       # join two; the right one wins
```
```out
big 20
{'chai': 13, 'coffee': 20}
{'sugar': 3, 'milk': True}
```

::: warn Do not change the size while you walk
Adding or deleting keys inside `for key in d:` gives *RuntimeError: dictionary changed size during iteration*. Walk over a copy: `for key in list(d):`.
:::

::: job In the interview
When a solution is slow because it searches in a loop, say: **"Can I trade memory for time and remember what I have seen in a dictionary?"** This single sentence solves a good part of all easy and medium questions.
:::

::: can I can…
- read and write values by key
- choose between `d[k]` and `d.get(k, 0)`
- count things and group things without help
- explain Two Sum with "have I seen the partner?"
:::

::: quiz
Q: d = {"a": 1}. What do d.get("b"), d.get("b", 5) and d["b"] give?
A: None, 5, and a KeyError.
Q: Count the letters of a word in two lines without Counter.
A: d = {} and: for ch in word: d[ch] = d.get(ch, 0) + 1
Q: Does `12 in owes` look at the values?
A: No, only at the keys. Use `12 in owes.values()`, which is slow because it looks at all.
Q: How do you find the key with the smallest value?
A: min(d, key=d.get)
Q: Why must keys be unchangeable?
A: The place of a key is calculated from its contents. If the contents changed, nobody would find it again.
:::
