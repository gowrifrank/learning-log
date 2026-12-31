# Queues: whoever comes first gets tea first
> The fairest thing in the world, and the engine behind every "shortest way".

::: story The queue at platform 1
The 7:40 comes in. Forty people want chai. Raju has a simple rule: new ones join **at the back**, tea is given **at the front**. Nobody waits forever.

"The opposite of the plates," says Bittu. Exactly. Stack: *last in, first out* (**LIFO**). Queue: *first in, first out* (**FIFO**).
:::

## Use a deque, not a list

```python
from collections import deque

q = deque(["Asha", "Bilal"])
q.append("Chen")                               # join at the back
print(q.popleft(), "gets tea,", list(q), "are waiting")
```
```out
Asha gets tea, ['Bilal', 'Chen'] are waiting
```

With a list, `pop(0)` works too. But then everyone moves up one place: O(n). Measured with 100,000 people, all served once: list **492 ms**, deque **2.4 ms**. This single word turns "too slow" into "accepted".

`deque` is said "deck": *double-ended queue*. Both ends are fast. The middle is not: `q[50000]` costs O(n).

| | list | deque |
|---|---|---|
| `append`, `pop` at the back | O(1) | O(1) |
| at the front | O(n) | **O(1)** |
| `x[i]` in the middle | **O(1)** | O(n) |
| `maxlen=5`: old ones drop out by themselves | no | yes |

```python
last = deque(maxlen=3)
for page in ["home", "tea", "cakes", "bill"]: last.append(page)
print(list(last))
```
```out
['tea', 'cakes', 'bill']
```

## What queues are for

**Somebody makes work, somebody does work, not at the same speed.** Between them stands a queue. Printers, message services, the orders of a shop, video calls. In Python between threads: `queue.Queue` (chapter 34), between asyncio tasks: `asyncio.Queue`.

And in DSA: **breadth-first search**. Look at everything that's one step away first, then everything two steps away, then three … Like a wave in water. You'll need it from chapter 61. Here's a first taste: how many steps does it take in a maze?

```python
def steps(maze, start, goal):
    q, seen = deque([(start, 0)]), {start}
    while q:
        (r, c), d = q.popleft()                        # always the one that has waited longest = nearest
        if (r, c) == goal: return d
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) and maze[nr][nc] == "." and (nr, nc) not in seen:
                seen.add((nr, nc)); q.append(((nr, nc), d + 1))
    return -1

maze = ["..#.",
        "#...",
        "..#."]
print(steps(maze, (0, 0), (2, 3)), steps(maze, (0, 0), (2, 0)))
```
```out
5 4
```

Swap `popleft()` for `pop()`, and the queue becomes a stack: then it runs deep into one corridor and finds *a* way, not the shortest.

## The ring: a queue in a fixed box

How is a queue built when you only have a plain array? The front moves on, the back moves on, and at the end of the array it starts again from the beginning: `% size`. Like the hand of a clock.

```python
class Ring:
    def __init__(self, size): self.a, self.head, self.n = [None] * size, 0, 0
    def put(self, x):
        if self.n == len(self.a): return False                 # full
        self.a[(self.head + self.n) % len(self.a)] = x; self.n += 1; return True
    def get(self):
        if self.n == 0: return None                            # empty
        x = self.a[self.head]; self.head = (self.head + 1) % len(self.a); self.n -= 1; return x

r = Ring(3); print([r.put(x) for x in "ABCD"], r.get(), r.put("D"), r.a)
```
```out
[True, True, True, False] A True ['D', 'B', 'C']
```

```array
D B C | 1 | front=1 back=0
```

Sound cards, keyboards, network cards and robots use rings: no memory is ever requested while running, so nothing can suddenly take longer.

## Two stacks make a queue

A favourite question. Pile up into the first stack. If somebody wants to leave and the second one is empty: tip the whole pile over. This turns the order around.

```python
class Queue2:
    def __init__(self): self.inn, self.out = [], []
    def put(self, x): self.inn.append(x)
    def get(self):
        if not self.out:
            while self.inn: self.out.append(self.inn.pop())    # tip over
        return self.out.pop()

q = Queue2(); q.put(1); q.put(2); a = q.get(); q.put(3); print(a, q.get(), q.get())
```
```out
1 2 3
```

"But tipping over is O(n)!" Yes, sometimes. But every plate is moved at most twice in its whole life. On average over all calls: **O(1)**, *amortised*, like `append` in chapter 40.

## The monotonic queue

The largest in the moving window (chapter 44) is a deque in which the useless ones are thrown out **at the back** and the old ones leave **at the front**. Stack and queue at the same time. That's why the deque needs two fast ends.

::: warn Two typical mistakes in breadth-first search
1. Marking as seen only when taking **out**. Then the same place gets into the queue many times. Mark when putting **in**.
2. `if x in q`: searching in a queue is O(n). Keep a set next to it.
:::

::: job Problems for practice
| Problem | Idea |
|---|---|
| 933 Number of Recent Calls | old ones leave at the front |
| 232 Queue using Stacks, 225 the reverse | tip over |
| 622 Design Circular Queue | ring with `%` |
| 239 Sliding Window Maximum | monotonic queue |
| 1091 Shortest Path in Binary Matrix | wave |
| 994 Rotting Oranges | wave from many starts at once |
| 649 Dota2 Senate | two queues |
| 862 Shortest Subarray with Sum at Least K | prefix sums + monotonic queue (hard) |
:::

::: can I can …
- [ ] explain LIFO and FIFO with plates and tea
- [ ] say why `pop(0)` is slow
- [ ] build a ring with `%`
- [ ] explain why a queue finds the shortest way
:::

::: quiz
Q: You put 1, 2, 3 into a stack and into a queue. What comes out first?
A: Stack: 3. Queue: 1.
Q: What happens with `deque(maxlen=3)` at the fourth `append`?
A: The oldest one, at the other end, drops out silently.
Q: In the ring with size 3: head = 2, two items inside. Where do they lie?
A: At place 2 and at place (2 + 1) % 3 = 0.
Q: Why does the wave find the shortest way?
A: It takes everything with distance 1 first, then distance 2, and so on. The first time it reaches the goal, there can't have been a shorter way.
:::
