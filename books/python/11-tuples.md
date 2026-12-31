# Tuples: packed and sealed
> Things that belong together and never change.

::: story The parcel
A parcel lies on the platform. On its label: *weight 4 kg, from Chennai, to Madurai.*

"May I change the weight?" asks Meera.

"No," says the parcel clerk and points at the seal. "A sealed parcel is a sealed parcel. If you want another one, pack a new one."

"Why so strict?"

"Because then everybody can trust the label."
:::

A **tuple** is like a list with a seal. Values in order, but it cannot be changed. The technical word for that is **immutable**.

```python
parcel = (4, "Chennai", "Madurai")
print(parcel[1], len(parcel), parcel[-1])
try:
    parcel[0] = 5
except TypeError as problem:
    print("no:", problem)
```
```out
Chennai 3 Madurai
no: 'tuple' object does not support item assignment
```

(`try … except` catches the error so that the program goes on: chapter 17.)

## List or tuple?

| | list `[ ]` | tuple `( )` |
|---|---|---|
| Can change | yes | no |
| Meaning | many things **of the same kind** | **one thing** with several parts |
| Example | all prices of today | a point (x, y), a date, a parcel |
| Key of a dictionary, member of a set | no | **yes** |

The last row is the practical reason. `visited.add((row, column))` works. With a list it does not.

::: warn The comma makes the tuple
```py
a = (5)       # just the number 5 in brackets
b = (5,)      # a tuple with one element
c = 1, 2      # also a tuple: brackets are optional
```
:::

## Unpacking: open all boxes at once

```python
weight, origin, goal = parcel                   # three names for three parts
print(f"{weight} kg from {origin} to {goal}")

first, *middle, last = [10, 20, 30, 40, 50]     # the star takes all the others
print(first, middle, last)

a, b = 1, 2
a, b = b, a                                     # swapping is unpacking, too
print(a, b)

for name, (row, seat) in [("Asha", (3, "A")), ("Bilal", (4, "C"))]:    # also inside a loop, also nested
    print(name, "sits in row", row, "seat", seat)
```
```out
4 kg from Chennai to Madurai
10 [20, 30, 40] 50
2 1
Asha sits in row 3 seat A
Bilal sits in row 4 seat C
```

If the numbers do not match, Python says *ValueError: too many values to unpack (expected 2)*. Nearly always it means: "the data has another shape than I thought". Print one element and look.

## Returning two answers

A function can hand back several values. In truth it hands back **one** tuple, and you unpack it:

```python
def shortest_and_longest(waits):
    return min(waits), max(waits)

low, high = shortest_and_longest([4, 11, 2, 7])
print("waiting between", low, "and", high, "minutes")
```
```out
waiting between 2 and 11 minutes
```

## Tuples compare from left to right

Like words in a dictionary: the first part decides, and only when it is equal the second is looked at.

```python
print((3, "b") < (3, "c"), (2, 99) < (3, 0))
trains = [(9, 40, "Express"), (8, 15, "Mail"), (9, 5, "Local")]
print(sorted(trains))            # by hour, then by minute, without any key
print(min(trains))               # the next train
```
```out
True True
[(8, 15, 'Mail'), (9, 5, 'Local'), (9, 40, 'Express')]
(8, 15, 'Mail')
```

This little rule is a hidden engine of many algorithms: heaps (chapter 54) and Dijkstra (chapter 63) push pairs like `(distance, place)`, and the smallest distance comes first by itself.

## Parts with names

`parcel[2]`: what was 2 again? Give the parts names:

```python
from typing import NamedTuple

class Parcel(NamedTuple):
    weight: float
    origin: str
    goal: str

p = Parcel(4, "Chennai", "Madurai")
print(p.goal, p[2], p)
heavier = p._replace(weight=6)          # a new parcel; the old one stays sealed
print(heavier.weight, p.weight)
```
```out
Madurai Madurai Parcel(weight=4, origin='Chennai', goal='Madurai')
6 4
```

Still a tuple, but readable. If you want a thing that may change, take a dataclass (chapter 23).

::: warn Sealed outside, soft inside
A tuple can *contain* a list, and that list can change: `t = ([1, 2], 3)`, then `t[0].append(9)` works. The seal protects the tuple, not what lives in it. Such a tuple cannot be a dictionary key, either.
:::

::: job In the interview
**"Why have tuples when there are lists?"** Three reasons: they say to the reader "this belongs together and will not change"; they can be keys and set members because they are *hashable*; and they need a little less memory. Give the example with `(row, column)` as a key.
:::

::: can I can…
- decide between list and tuple and give a reason
- unpack with a star
- return two values from a function
- say which of two tuples is smaller
:::

::: quiz
Q: What is the type of (7)? And of (7,)?
A: (7) is an int, (7,) is a tuple with one element.
Q: a, *b = "tea". What are a and b?
A: a is "t", b is ["e", "a"]: the star always gives a list.
Q: Which is smaller: (5, 1) or (4, 100)?
A: (4, 100). The first part decides.
Q: Why can (2, 3) be a key in a dictionary, but [2, 3] cannot?
A: A key must never change, because the dictionary finds it by its value. Lists can change.
:::
