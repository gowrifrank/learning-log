# Order and groups: topological sorting and union-find
> What has to come before what? And who belongs together? Two questions, two small wonder tools.

::: story First socks, then shoes
Bittu's first morning at the stall: "Light the stove. Boil water. Wash the cups. Pour." – "Boil the water *before* the stove is lit?" Raju writes arrows: stove → water → chai → pour. Cups → pour. "The cups can be washed at any time, but before pouring."

There are several right orders. And if somebody wrote *pour → stove*? Then **nobody could ever begin**. That's a cycle.
:::

## Topological sorting

Given: arrows "a before b". Wanted: an order in which all arrows point forwards, a **topological order**.

The simplest idea in the world (Kahn, 1962): whoever has **no open condition** can go. Do it, cross out its arrows, now others are free.

```python
from collections import defaultdict, deque

def order(tasks, arrows):
    after, waits = defaultdict(list), {t: 0 for t in tasks}
    for a, b in arrows: after[a].append(b); waits[b] += 1
    ready = deque(t for t in tasks if waits[t] == 0); out = []
    while ready:
        t = ready.popleft(); out.append(t)
        for n in after[t]:
            waits[n] -= 1
            if waits[n] == 0: ready.append(n)
    return out if len(out) == len(tasks) else None             # somebody is left: there's a cycle

jobs = ["pour", "cups", "chai", "water", "stove"]
arrows = [("stove", "water"), ("water", "chai"), ("chai", "pour"), ("cups", "pour")]
print(order(jobs, arrows))
print(order(jobs, arrows + [("pour", "stove")]))
```
```out
['cups', 'stove', 'water', 'chai', 'pour']
None
```

So the same function also answers: **is there a cycle?**

You see this every day: `pip` installs packages in the right order, `make` compiles files, Excel calculates cells, a neural network calculates its layers backwards (chapter 35), a robot program starts its parts.

Python has it built in, and even tells you what can run **at the same time**:

```python
from graphlib import TopologicalSorter, CycleError

ts = TopologicalSorter()
for a, b in arrows: ts.add(b, a)                               # b waits for a
ts.prepare(); step = 1
while ts.is_active():
    now = ts.get_ready(); print(f"round {step}: {sorted(now)}"); ts.done(*now); step += 1
```
```out
round 1: ['cups', 'stove']
round 2: ['water']
round 3: ['chai']
round 4: ['pour']
```

## Three colours: finding a cycle with DFS

White = not touched yet. Grey = I'm **inside** it right now. Black = completely finished. If I meet a *grey* one, I've run in a circle.

```python
def has_cycle(g):
    WHITE, GREY, BLACK = 0, 1, 2; colour = defaultdict(int)
    def go(a):
        colour[a] = GREY
        for b in g.get(a, []):
            if colour[b] == GREY or colour[b] == WHITE and go(b): return True
        colour[a] = BLACK
        return False
    return any(colour[a] == WHITE and go(a) for a in list(g))

print(has_cycle({1: [2, 3], 2: [4], 3: [4]}), has_cycle({1: [2], 2: [3], 3: [1]}))
```
```out
False True
```

::: warn Why two colours aren't enough
In the first example you reach 4 twice: over 2 and over 3. That's **no** cycle, only two ways to the same place. With only "seen / not seen" you'd raise a false alarm. Black says: "I've been here, and there's no circle behind it."
:::

In graphs **without** direction it's simpler: a cycle exists if you meet a seen node that isn't the one you just came from.

## Union-find: who belongs together?

::: story The friendship circles
In the school yard groups form. Every group has one speaker. If two groups become friends, one speaker becomes the assistant of the other. "Do Asha and Farid belong together?" Ask both: *who's your speaker? And who's his? …* until the top. The same one? Yes.
:::

Two questions, both almost for free:

- `find(x)`: who's the speaker of x's group?
- `union(a, b)`: put the two groups together

```python
class Groups:
    def __init__(self, n): self.boss, self.size, self.count = list(range(n)), [1] * n, n
    def find(self, x):
        while self.boss[x] != x:
            self.boss[x] = self.boss[self.boss[x]]             # on the way up: shorten the way for the next one
            x = self.boss[x]
        return x
    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b: return False                                # already together
        if self.size[a] < self.size[b]: a, b = b, a            # the small group joins the large one
        self.boss[b] = a; self.size[a] += self.size[b]; self.count -= 1
        return True

g = Groups(6)
print([g.union(*e) for e in ((0, 1), (2, 3), (1, 3), (0, 2))])
print(g.count, g.find(0) == g.find(3), g.find(0) == g.find(5), g.size[g.find(0)])
```
```out
[True, True, True, False]
3 True False 4
```

The two little tricks (shorten the way, small joins large) make it so fast that you can say "practically O(1)". Mathematically it's O(α(n)), and α(n) is at most 4 for every number that fits into this universe.

| | BFS / DFS | Union-find |
|---|---|---|
| all edges known from the start | ✓ | ✓ |
| edges keep **arriving**, questions in between | search again every time | ✓ made for this |
| edges disappear | search again | ✗ (or go through time backwards) |
| the way from a to b | ✓ | ✗ only yes or no |

## The edge that's too much

*A tree got one edge too many. Which one?* Put the edges in one after the other. The first one whose two ends **already belong together** closes the circle.

```python
def too_much(edges):
    g = Groups(len(edges) + 1)
    for a, b in edges:
        if not g.union(a, b): return a, b

print(too_much([(1, 2), (2, 3), (3, 4), (1, 4), (1, 5)]))
```
```out
(1, 4)
```

## Melting accounts together

*Every account has a name and e-mail addresses. If two accounts share an address, they're the same person.* Addresses are connected through accounts: union-find with a dictionary instead of a list.

```python
def same_people(accounts):
    owner, g = {}, Groups(len(accounts))
    for i, (_, *mails) in enumerate(accounts):
        for m in mails: g.union(i, owner.setdefault(m, i))
    out = defaultdict(set)
    for i, (_, *mails) in enumerate(accounts): out[g.find(i)] |= set(mails)
    return [[accounts[i][0], *sorted(m)] for i, m in out.items()]

for p in same_people([["Asha", "a@x", "asha@y"], ["Bilal", "b@x"], ["Asha", "asha@y", "a@z"], ["Asha", "other@x"]]): print(p)
```
```out
['Asha', 'a@x', 'a@z', 'asha@y']
['Bilal', 'b@x']
['Asha', 'other@x']
```

The last Asha is somebody else: same name, but no shared address.

## The alphabet of the aliens

*A dictionary in a foreign language is sorted. What's the order of its letters?* Compare neighbours: the first letter in which they differ gives an arrow. Then sort topologically.

```python
def alphabet(words):
    letters, arrows = sorted(set("".join(words))), set()
    for a, b in zip(words, words[1:]):
        for x, y in zip(a, b):
            if x != y: arrows.add((x, y)); break
        else:
            if len(a) > len(b): return None                    # "abc" before "ab" is impossible
    return "".join(order(letters, sorted(arrows)) or [])

print(alphabet(["wrt", "wrf", "er", "ett", "rftt"]))
```
```out
wertf
```

::: job In the interview
Key words: **"prerequisite"**, **"depends on"**, **"in which order"** → topological. **"connected"**, **"same group"**, **"merge"**, **"one after the other"** → union-find.

| Problem | Idea |
|---|---|
| 207 / 210 Course Schedule I, II | Kahn |
| 802 Find Eventual Safe States | three colours |
| 269 Alien Dictionary | arrows from neighbours |
| 310 Minimum Height Trees | peel off the leaves, ring by ring |
| 2115 Find All Possible Recipes | Kahn |
| 547 Number of Provinces | groups |
| 323 Number of Connected Components | groups |
| 684 Redundant Connection | the edge that's too much |
| 721 Accounts Merge | e-mails |
| 128 Longest Consecutive Sequence | set, or union-find |
| 990 Satisfiability of Equality Equations | first all "==", then check "!=" |
| 305 Number of Islands II | land keeps arriving |
:::

::: can I can …
- write Kahn's algorithm and say how it notices a cycle
- explain the three colours
- write union-find by heart, with both tricks
- decide between BFS and union-find
:::

::: quiz
Q: In Kahn's algorithm, 5 of 8 tasks come out. What does that mean?
A: There's a cycle among the other three (or they wait for a cycle). None of them can ever begin.
Q: Is there always exactly one right order?
A: No, often many. Exactly one if at every moment only a single task is ready.
Q: Why does the small group join the large one and not the other way round?
A: Only the small group gets one step further away from the speaker. Each time this happens to you, your group at least doubles. That can happen at most log n times.
Q: 1,000,000 friendships arrive one after the other. After each one you're asked: "how many groups are there now?"
A: Union-find with a counter: every successful `union` makes it one less.
:::
