# Hashing: the magic chest of drawers
> Don't search. Calculate where it is.

::: story The lost property office
In the lost property office Chen has 1,000 umbrellas. Whoever asks for theirs waits for ten minutes. Asha has an idea: a chest with 26 drawers. Umbrella of Bilal? Drawer B. She opens **one** drawer and finds two umbrellas, Bilal's and Bittu's. A quick look, done.

She didn't search. She turned the name into a drawer number.
:::

That's a **hash table**: `dict` and `set` are both built like this. A **hash function** turns the key into a number, the number says which drawer.

## Build your own

```python
class Chest:
    def __init__(self, drawers=4):
        self.drawers = [[] for _ in range(drawers)]; self.count = 0

    def _drawer(self, key):
        return self.drawers[hash(key) % len(self.drawers)]

    def put(self, key, value):
        d = self._drawer(key)
        for pair in d:
            if pair[0] == key: pair[1] = value; return       # already there: new value
        d.append([key, value]); self.count += 1
        if self.count > 2 * len(self.drawers): self._grow()

    def get(self, key, default=None):
        for k, v in self._drawer(key):
            if k == key: return v
        return default

    def _grow(self):                                          # bigger chest, sort everything in again
        old = [p for d in self.drawers for p in d]
        self.drawers = [[] for _ in range(2 * len(self.drawers))]
        for k, v in old: self._drawer(k).append([k, v])

c = Chest()
for n in range(100): c.put(n * 7, f"umbrella {n}")
print(c.get(21), c.get(22, "not here"), len(c.drawers), max(len(d) for d in c.drawers))
```
```out
umbrella 3 not here 64 2
```

100 umbrellas, and in no drawer are there more than two. Looking up means: calculate one number, look through one short drawer. **O(1) on average**, however many umbrellas there are.

| Word | Meaning |
|---|---|
| **collision** | two different keys in the same drawer. Normal, no mistake |
| **load factor** | items per drawer. If it gets too high, the chest grows |
| **worst case** | all in one drawer: O(n). In practice this practically never happens |

Python's own `dict` doesn't use small lists in the drawers. If the place is taken, it tries another one by a fixed rule (*open addressing*). And it keeps the order in which things were put in.

## The law of the keys

::: key Two rules
1. **Equal things must have the same hash.** Otherwise you'd look for one and the same umbrella in two drawers.
2. **A key must never change** while it's in the chest. Otherwise it lies in the wrong drawer and nobody finds it again.
:::

That's why lists aren't allowed as keys, but tuples are. For your own class you write both, or let `@dataclass(frozen=True)` do it:

```python
class Seat:
    def __init__(self, row, n): self.row, self.n = row, n
    def __eq__(self, other): return (self.row, self.n) == (other.row, other.n)
    def __hash__(self): return hash((self.row, self.n))      # the same parts as in __eq__

taken = {Seat("A", 1)}
print(Seat("A", 1) in taken, Seat("A", 2) in taken)
try: {[1, 2]: "x"}
except TypeError as e: print(e)
```
```out
True False
unhashable type: 'list'
```

## The four big tricks

### 1. "Have I seen it before?" → set

```python
def first_repeat(a):
    seen = set()
    for x in a:
        if x in seen: return x
        seen.add(x)

print(first_repeat([3, 1, 4, 1, 5]))
```
```out
1
```

### 2. "What do I still need?" → dict (Two Sum)

Two prices should add up to the goal. When I stand at `x`, I'm looking for `goal - x`. Has it been there already?

```python
def two_sum(a, goal):
    where = {}                                 # number -> its place
    for i, x in enumerate(a):
        if goal - x in where: return [where[goal - x], i]
        where[x] = i                           # only NOW write it down

print(two_sum([11, 2, 15, 7], 9), two_sum([5, 5], 10))
```
```out
[1, 3] [0, 1]
```

One loop. Because `x` is only written down *after* looking, no number is ever paired with itself, and `[5, 5]` still works.

### 3. "How many of each?" → Counter

```python
from collections import Counter
order = "chai chai samosa chai lassi samosa".split()
c = Counter(order)
print(c["chai"], c["tea"], c.most_common(2))
print(Counter("aabbc") - Counter("abc"))
```
```out
3 0 [('chai', 3), ('samosa', 2)]
Counter({'a': 1, 'b': 1})
```

### 4. "Which ones belong together?" → dict of lists

The art lies in finding the **right key**: something that's the same for all that belong together.

```python
from collections import defaultdict

def groups(words, key):
    d = defaultdict(list)
    for w in words: d[key(w)].append(w)
    return list(d.values())

words = ["tea", "eat", "tan", "ate", "nat", "bat"]
print(groups(words, lambda w: "".join(sorted(w))))
```
```out
[['tea', 'eat', 'ate'], ['tan', 'nat'], ['bat']]
```

| Belongs together | Key |
|---|---|
| anagrams | the sorted letters |
| the same diagonal in a grid | `row - column` (or `row + column` for the other one) |
| points on a line through one point | the slope as a shortened fraction |
| words shifted by the same amount | the distances between the letters |

## The masterpiece: longest run

`[100, 4, 200, 1, 3, 2]` → the longest run of consecutive numbers is 1, 2, 3, 4: length **4**. With sorting that's easy, O(n log n). Can it be O(n)?

```python
def longest_run(a):
    s, best = set(a), 0
    for x in s:
        if x - 1 not in s:                     # only start where a run really begins
            end = x
            while end + 1 in s: end += 1
            best = max(best, end - x + 1)
    return best

print(longest_run([100, 4, 200, 1, 3, 2]))
```
```out
4
```

It looks like a loop inside a loop. But the inner one only starts at the *beginning* of a run, so each number is visited at most twice: **O(n)**. A very popular interview question, because you have to give the reason for this.

::: warn When hashing doesn't help
A chest of drawers has no order. *"The next larger one"*, *"all between 10 and 20"*, *"the smallest"*: for these you need sorting (50), binary search (51), a heap (54) or a search tree (53). A dict only answers: **exactly this one, yes or no?**
:::

::: fun Same text, other number
Call `hash("chai")` in two different runs of Python and you get two different numbers. That's on purpose: otherwise an attacker could send a web server thousands of words that all land in the same drawer, and make it as slow as a list. So never save the result of `hash()` in a file. For that there's `hashlib`.
:::

::: job Problems for practice
| Problem | Idea |
|---|---|
| 1 Two Sum | what do I still need? |
| 217 Contains Duplicate, 202 Happy Number | seen before? |
| 49 Group Anagrams | the right key |
| 128 Longest Consecutive Sequence | only start at the beginning |
| 347 Top K Frequent Elements | Counter, then a heap or buckets |
| 36 Valid Sudoku | one set per row, column and box |
| 380 Insert Delete GetRandom O(1) | dict **and** list together |
| 146 LRU Cache | dict and linked list, chapter 71 |
:::

::: can I can …
- [ ] build a small hash table and explain every line
- [ ] name the two rules for keys
- [ ] solve Two Sum in one loop and say why it's correct
- [ ] find a good key for grouping
- [ ] say when a dict is the wrong tool
:::

::: quiz
Q: Two keys land in the same drawer. Is something broken?
A: No, that's a collision, and quite normal. In the drawer the keys are compared one by one.
Q: You define `__eq__` but forget `__hash__`. What does Python do?
A: The class can then no longer be hashed. It's not allowed in a set or as a key: "unhashable type".
Q: Why does `two_sum` write the number down only after looking?
A: So that a number doesn't find itself: `[5]` with goal 10 must not give an answer.
Q: Why is `longest_run` O(n) although there's a while in a for?
A: The while only runs from the start of a run. Every number belongs to only one run, so altogether at most about 2n steps.
Q: Which tool for "all orders between 5 and 6 o'clock"?
A: Not a dict. Sort and use binary search, or a search tree.
:::
