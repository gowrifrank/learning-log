# Building machines: LRU, LFU and other design problems
> Not "find the answer", but "build a box that can do these four things, and all of them fast".

::: story Three places on the counter
On the counter there's only room for three jars. All the others stand in the cellar, 40 steps down. When somebody orders cardamom, and it isn't up here, Raju has to go down, and something has to give way.

"Which jar do you take away?" asks Meera.

"The one I **haven't touched for the longest time**. What I needed just now, I'll soon need again."
:::

That small shelf is called a **cache**, and the rule is **LRU** (*least recently used*). Your processor has several of them, so has your browser and every database. In interviews it's one of the most popular questions of all.

## How to tackle a design problem

1. Write down all the **commands**, and next to each its wished-for speed.
2. For each command, ask: which box can do that fast? (table below)
3. If no box can do everything, **combine two**. Each one covers the weakness of the other.
4. Write one sentence that must be true after *every* command (an **invariant**). For example: "The most recently used one is always at the right."

| I need … | Box |
|---|---|
| find by name, O(1) | dict |
| take something out of the middle, O(1) | doubly linked list (with a dict that points to the nodes) |
| choose at random, O(1) | list |
| the smallest at any time | heap |
| everything in order, search in between | sorted list + `bisect` |
| the last so many seconds | deque |

## LRU in nine lines

`OrderedDict` from the standard library is a dict that can move an entry to the end.

```python
from collections import OrderedDict

class LRU:
    def __init__(self, room): self.room, self.d = room, OrderedDict()
    def get(self, key):
        if key not in self.d: return -1
        self.d.move_to_end(key)                                # just used: to the right
        return self.d[key]
    def put(self, key, value):
        self.d[key] = value; self.d.move_to_end(key)
        if len(self.d) > self.room: self.d.popitem(last=False)     # the leftmost one hasn't been used for longest

shelf = LRU(3)
for jar in ("ginger", "mint", "clove"): shelf.put(jar, len(jar))
shelf.get("ginger"); shelf.put("cardamom", 8)
print(list(shelf.d), shelf.get("mint"))
```
```out
['clove', 'ginger', 'cardamom'] -1
```

Mint had to go: ginger had been used in between.

## And now by hand

"Nice," says the interviewer. "And without `OrderedDict`?" That's what they really want to see: **dict + doubly linked list**.

- The dict finds the node by name in O(1).
- In the doubly linked list, every node knows its left **and** its right neighbour. So it can be taken out in O(1), without searching.
- Two dummies (chapter 48), one at each end, save all the special cases.

```flow
left dummy | oldest side
mint | first to go
clove | in between
ginger | just used
right dummy | newest side
```

```python
class Jar:
    __slots__ = "key", "value", "left", "right"
    def __init__(self, key=None, value=None): self.key, self.value = key, value

class HandLRU:
    def __init__(self, room):
        self.room, self.find, self.old, self.new = room, {}, Jar(), Jar()
        self.old.right, self.new.left = self.new, self.old
    def out(self, jar): jar.left.right, jar.right.left = jar.right, jar.left
    def in_front(self, jar):                                   # directly to the left of the right dummy
        jar.left, jar.right = self.new.left, self.new
        jar.left.right = jar.right.left = jar
    def get(self, key):
        if key not in self.find: return -1
        jar = self.find[key]; self.out(jar); self.in_front(jar)
        return jar.value
    def put(self, key, value):
        if key in self.find: self.out(self.find[key])
        jar = self.find[key] = Jar(key, value); self.in_front(jar)
        if len(self.find) > self.room:
            oldest = self.old.right
            self.out(oldest); del self.find[oldest.key]

import random
random.seed(1); a, b = LRU(20), HandLRU(20)
for _ in range(100_000):
    k = random.randrange(40)
    if random.random() < .5: assert a.get(k) == b.get(k)
    else: v = random.random(); a.put(k, v); b.put(k, v)
print("100,000 commands, always the same answer")
```
```out
100,000 commands, always the same answer
```

::: warn Why does the node know its own key?
When you throw out the oldest node, you must delete it from the dict, too. For that you need its key. Almost everybody forgets this the first time.
:::

Did you notice the test at the end? Two different versions, the same random commands, always the same answer? That's one of the strongest tests there is (chapter 27), and it costs five lines.

## LFU: the least *often* used

*LeetCode 460.* Now the jar that was used the fewest **times** has to go. If several are equal, the one that hasn't been used for longest.

Idea: one LRU shelf **per count**. Whoever is used moves from shelf 3 to shelf 4. And remember the lowest shelf that isn't empty.

```python
from collections import defaultdict

class LFU:
    def __init__(self, room):
        self.room, self.low = room, 0
        self.value, self.count, self.shelf = {}, {}, defaultdict(OrderedDict)
    def use(self, key):
        c = self.count[key]; del self.shelf[c][key]
        if not self.shelf[c] and self.low == c: self.low += 1
        self.count[key] = c + 1; self.shelf[c + 1][key] = None
    def get(self, key):
        if key not in self.value: return -1
        self.use(key); return self.value[key]
    def put(self, key, value):
        if key in self.value: self.value[key] = value; self.use(key); return
        if len(self.value) == self.room:
            old, _ = self.shelf[self.low].popitem(last=False)
            del self.value[old], self.count[old]
        self.value[key] = value; self.count[key] = self.low = 1; self.shelf[1][key] = None

c = LFU(2); c.put("a", 1); c.put("b", 2); c.get("a"); c.put("c", 3)
print(c.get("b"), c.get("c"), c.get("a")); c.put("d", 4); print(c.get("c"), c.get("a"), c.get("d"))
```
```out
-1 3 1
-1 1 4
```

Why is `low += 1` enough, and no search is needed? Because the jar just moved exactly one shelf higher. So shelf `low + 1` certainly isn't empty. And a new jar always starts on shelf 1.

## Insert, delete, choose at random, all in O(1)

*LeetCode 380.* A set can insert and delete, but it can't choose fairly at random. A list can choose, but not delete in the middle. Together they can. The trick when deleting: **swap with the last one**, then `pop()`.

```python
class Bag:
    def __init__(self): self.items, self.place = [], {}
    def add(self, x):
        if x in self.place: return False
        self.place[x] = len(self.items); self.items.append(x); return True
    def remove(self, x):
        if x not in self.place: return False
        i, last = self.place.pop(x), self.items.pop()
        if last != x: self.items[i] = last; self.place[last] = i
        return True
    def any(self): return random.choice(self.items)

b = Bag(); [b.add(x) for x in "ABCDE"]; b.remove("B")
print(b.items, b.place, b.remove("Z"), b.any() in "ACDE")
```
```out
['A', 'E', 'C', 'D'] {'A': 0, 'C': 2, 'D': 3, 'E': 1} False True
```

## A dictionary with a memory

*LeetCode 981: What did chai cost at 10:30?* For each name a list with (time, value). The times only grow, so the list is already sorted, and `bisect` finds the right place.

```python
from bisect import bisect_right

class TimeMap:
    def __init__(self): self.d = defaultdict(list)
    def set(self, key, value, time): self.d[key].append((time, value))
    def get(self, key, time):
        i = bisect_right(self.d[key], time, key=lambda tv: tv[0])
        return self.d[key][i - 1][1] if i else None

t = TimeMap(); t.set("chai", 10, 900); t.set("chai", 12, 1030)
print(t.get("chai", 859), t.get("chai", 1029), t.get("chai", 2000))
```
```out
None 10 12
```

## At most five a minute: a rate limiter

Almost every web service has one, so that nobody orders a million times a second. Per customer a deque with the last times. What's older than a minute falls out at the front.

```python
from collections import deque

class Limiter:
    def __init__(self, most, seconds): self.most, self.seconds, self.d = most, seconds, defaultdict(deque)
    def allowed(self, who, now):
        q = self.d[who]
        while q and q[0] <= now - self.seconds: q.popleft()
        if len(q) == self.most: return False
        q.append(now); return True

l = Limiter(3, 60)
print([l.allowed("Bittu", t) for t in (0, 10, 20, 30, 59, 60, 61, 75)])
```
```out
[True, True, True, False, False, True, False, True]
```

## A little cheating: the Bloom filter

Is this one of a billion known bad addresses? A set would need many gigabytes. A **Bloom filter** needs about 10 *bits* per entry. It answers "surely not" or "probably yes". For each entry, several hash functions each switch on one bit. When asking: is even one of them off? Then it was surely never there.

```python
from hashlib import blake2b

class Bloom:
    def __init__(self, bits, k): self.bits, self.k, self.box = bits, k, bytearray(bits // 8 + 1)
    def spots(self, x):
        h = blake2b(x.encode(), digest_size=32).digest()
        return [int.from_bytes(h[4 * i:4 * i + 4]) % self.bits for i in range(self.k)]
    def add(self, x):
        for s in self.spots(x): self.box[s // 8] |= 1 << s % 8
    def maybe(self, x): return all(self.box[s // 8] >> s % 8 & 1 for s in self.spots(x))

f = Bloom(100_000, 7)
for i in range(10_000): f.add(f"bad{i}")
print(len(f.box), "bytes;", all(f.maybe(f"bad{i}") for i in range(10_000)),
      f"; wrongly suspected: {sum(f.maybe(f'good{i}') for i in range(100_000)) / 1000:.2f} %")
```
```out
12501 bytes; True ; wrongly suspected: 0.85 %
```

Ten bits per entry, less than one percent false alarms, and it never misses one. Databases use this to avoid looking on the hard disk for nothing.

::: job In the interview
First ask: How large? How many commands? May I use the standard library? Then say the two boxes and the invariant, and **only then** write.

| Problem | Boxes |
|---|---|
| 146 LRU Cache | dict + doubly linked list |
| 460 LFU Cache | dict + one LRU per count |
| 380 Insert Delete GetRandom O(1) | list + dict |
| 981 Time Based Key-Value Store | dict of sorted lists |
| 155 Min Stack | stack that also remembers the minimum (chapter 46) |
| 295 Find Median from Data Stream | two heaps (chapter 54) |
| 355 Design Twitter | dict + heap (merge the newest) |
| 362 Design Hit Counter | deque |
| 1146 Snapshot Array | a sorted list per place |
| 432 All O\`one Data Structure | doubly linked list of counts |
:::

::: can I can …
- say why a dict alone isn't enough for LRU, and a list alone isn't either
- write LRU by hand, with two dummies
- delete from the middle of a list in O(1) if the order doesn't matter
- test two versions against each other with random commands
:::

::: quiz
Q: Room for 2. put a, put b, get a, put c. Who's out?
A: b. a had just been used.
Q: Why a *doubly* linked list and not a singly linked one?
A: To take out a node, you must change its left neighbour. In a singly linked one you'd have to search for it from the front.
Q: In `Bag.remove`, why swap with the last one?
A: Only at the end can a list delete in O(1). Everywhere else everything behind it has to move up.
Q: A Bloom filter says "probably yes". What do you do?
A: Look it up in the slow, exact store. With "surely not" you save yourself the trip.
Q: Get and put on an LFU: is there a loop anywhere?
A: No. All the steps are dict steps and moves of one entry, so O(1).
:::
