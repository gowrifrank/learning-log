# The shortest way: Dijkstra and friends
> Few stops isn't the same as few kilometres. How a map app finds the way in a moment.

::: story The delivery
Raju's nephew Chen delivers chai by bicycle. From the station to the temple there are two ways: straight over the hill (9 minutes) or past the market and the well (2 + 3 + 1 = 6 minutes). "More corners, but quicker!"

BFS would have taken the hill: only one edge. As soon as the edges have **lengths**, you need a better idea. Edsger Dijkstra had it in 1956, in a café in Amsterdam, in twenty minutes and without paper.
:::

## The idea: always the nearest one next

Imagine water that runs out of the start through all the pipes, everywhere equally fast. It reaches the nearest place first, then the next nearest … Whenever it arrives somewhere **for the first time**, that was the shortest way there.

In code: a **heap** (chapter 54) always gives you the place with the smallest distance. It's finished for good. From there, look at whether its neighbours have now got cheaper (this is called **relaxing**).

```python
import heapq
from collections import defaultdict
from math import inf

roads = [("station", "temple", 9), ("station", "market", 2), ("market", "well", 3), ("well", "temple", 1),
         ("market", "school", 7), ("temple", "school", 2)]
g = defaultdict(list)
for a, b, m in roads: g[a].append((b, m)); g[b].append((a, m))

def dijkstra(g, start):
    dist, came = {start: 0}, {start: None}; heap = [(0, start)]
    while heap:
        d, here = heapq.heappop(heap)
        if d > dist[here]: continue                            # an old note: meanwhile there's a shorter way
        for there, m in g[here]:
            if d + m < dist.get(there, inf):
                dist[there], came[there] = d + m, here
                heapq.heappush(heap, (d + m, there))
    return dist, came

dist, came = dijkstra(g, "station")
print(dist)
x, way = "school", []
while x: way.append(x); x = came[x]
print(" → ".join(way[::-1]))
```
```out
{'station': 0, 'temple': 6, 'market': 2, 'well': 5, 'school': 8}
station → market → well → temple → school
```

Follow it with your finger:

| Taken out | Distances now | In the heap afterwards |
|---|---|---|
| station 0 | temple 9, market 2 | market 2, temple 9 |
| market 2 | well 5, school 9 | well 5, temple 9, school 9 |
| well 5 | temple **6** (instead of 9) | temple 6, temple 9 (old), school 9 |
| temple 6 | school **8** (instead of 9) | school 8, temple 9 (old), school 9 (old) |
| school 8 | – | only old notes |

Cost: **O(E log V)**: every edge puts at most one note into the heap.

::: warn Never with negative numbers
Dijkstra says: "the nearest is finished for good, because every detour only makes it longer." If an edge has **−5**, that's a lie. Then you need Bellman-Ford.
:::

## Bellman-Ford: slow, but afraid of nothing

*Go through **all** the edges and ask: does this one make something shorter? And that n − 1 times.* Because the longest sensible way has n − 1 edges. If something still gets shorter in round n, there's a circle in which you earn money for ever.

```python
def bellman_ford(n, edges, start):
    dist = [inf] * n; dist[start] = 0
    for round_ in range(n):
        better = False
        for a, b, w in edges:
            if dist[a] + w < dist[b]: dist[b] = dist[a] + w; better = True
        if not better: return dist
    return "a circle with a gain"

print(bellman_ford(4, [(0, 1, 4), (0, 2, 5), (2, 1, -3), (1, 3, 2)], 0))
print(bellman_ford(3, [(0, 1, 1), (1, 2, -2), (2, 0, 0)], 0))
```
```out
[0, 2, 5, 4]
a circle with a gain
```

*"At most k changes of plane"* is Bellman-Ford with only k + 1 rounds. But copy the list before each round, otherwise you fly two legs in a single one:

```python
def cheapest(n, flights, a, b, k):
    dist = [inf] * n; dist[a] = 0
    for _ in range(k + 1):
        old = dist[:]
        for x, y, w in flights: dist[y] = min(dist[y], old[x] + w)
    return dist[b] if dist[b] < inf else -1

flights = [(0, 1, 100), (1, 2, 100), (2, 3, 100), (0, 3, 500)]
print([cheapest(4, flights, 0, 3, k) for k in (0, 1, 2)])
```
```out
[500, 500, 300]
```

## Everyone to everyone: Floyd-Warshall

Three loops, five lines. For every place in between: is it shorter over there?

```python
def all_pairs(n, edges):
    d = [[0 if i == j else inf for j in range(n)] for i in range(n)]
    for a, b, w in edges: d[a][b] = d[b][a] = min(w, d[a][b])
    for via in range(n):                                       # the place in between MUST be the outermost loop
        for i in range(n):
            for j in range(n): d[i][j] = min(d[i][j], d[i][via] + d[via][j])
    return d

for row in all_pairs(4, [(0, 1, 3), (1, 2, 1), (2, 3, 4), (0, 3, 10)]): print(row)
```
```out
[0, 3, 4, 8]
[3, 0, 1, 5]
[4, 1, 0, 4]
[8, 5, 4, 0]
```

O(n³): wonderful up to about 400 places, impossible for 10,000.

## Only zeros and ones

*Walk through a grid. Free fields cost 0, a wall costs 1 (you have to knock it down). As few walls as possible.* No heap needed. A deque is enough: steps with cost 0 go to the **front**, steps with cost 1 to the back. Then it's always sorted.

```python
from collections import deque

def walls_to_break(grid):
    R, C = len(grid), len(grid[0]); dist = {(0, 0): 0}; line = deque([(0, 0)])
    while line:
        r, c = line.popleft()
        for q in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= q[0] < R and 0 <= q[1] < C:
                wall = grid[q[0]][q[1]] == "#"; d = dist[r, c] + wall
                if d < dist.get(q, inf): dist[q] = d; (line.append if wall else line.appendleft)(q)
    return dist[R - 1, C - 1]

print(walls_to_break([".#.", "##.", "..."]), walls_to_break(["..#", "#..", "#.."]))
```
```out
1 0
```

## A*: Dijkstra with a nose

Dijkstra searches in circles in all directions, including away from the goal. **A\*** (say "A star") adds a guess: *distance so far + straight line to the goal*. Whoever goes the wrong way gets expensive and waits.

```python
def search(size, start, goal, nose):
    guess = lambda p: (abs(p[0] - goal[0]) + abs(p[1] - goal[1])) * nose
    wall = {(20, y) for y in range(5, 35)}                     # a long wall in the middle
    dist, heap, looked = {start: 0}, [(guess(start), start)], 0
    while heap:
        f, p = heapq.heappop(heap)
        if f > dist[p] + guess(p): continue
        looked += 1
        if p == goal: return dist[p], looked
        for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)):
            if q not in wall and 0 <= q[0] < size and 0 <= q[1] < size and dist[p] + 1 < dist.get(q, inf):
                dist[q] = dist[p] + 1; heapq.heappush(heap, (dist[q] + guess(q), q))

print("Dijkstra:", search(40, (5, 10), (35, 12), 0))
print("A*:      ", search(40, (5, 10), (35, 12), 1))
```
```out
Dijkstra: (44, 1163)
A*:       (44, 406)
```

The same length of way, but fewer fields looked at. The condition: the guess must **never be too large**. The straight line is always safe. Robots, game characters and map apps search like this.

## Which one do I take?

| Edges | Algorithm | Cost |
|---|---|---|
| all the same length | BFS | V + E |
| only 0 and 1 | deque | V + E |
| positive | **Dijkstra** | E log V |
| positive, one goal, a good guess | A* | often far less |
| negative too | Bellman-Ford | V · E |
| all to all, few places | Floyd-Warshall | V³ |
| no cycles at all | sort topologically, then go through once | V + E |

::: tip "Way" can mean many things
"Distance" needn't be metres. Replace **plus** by **max**, and Dijkstra finds the way whose *steepest step* is as small as possible (1631, 778). Replace it by **times** with probabilities (largest first), and it finds the *safest* way (1514). The only condition: longer may never become better.
:::

::: job In the interview
| Problem | Idea |
|---|---|
| 743 Network Delay Time | Dijkstra, then the maximum |
| 787 Cheapest Flights Within K Stops | Bellman-Ford with k + 1 rounds |
| 1631 Path With Minimum Effort | Dijkstra with max |
| 778 Swim in Rising Water | Dijkstra with max |
| 1514 Path with Maximum Probability | Dijkstra with times |
| 1334 Find the City With the Smallest Number of Neighbors | Floyd-Warshall |
| 399 Evaluate Division | edges with times, BFS |
| 1293 Shortest Path in a Grid with Obstacles Elimination | node = (place, walls left) |
| 1976 Number of Ways to Arrive at Destination | count along with it |
| 1368 Minimum Cost to Make at Least One Valid Path | zeros and ones |

Say why no negative edges are allowed. That's the favourite follow-up question.
:::

::: can I can …
- write Dijkstra with a heap by heart
- explain the line `if d > dist[here]: continue`
- get the way itself, not only its length
- choose the right one from the table
:::

::: quiz
Q: Why does Dijkstra fail with negative edges?
A: It finishes the nearest place for good. A later way with a negative edge could be shorter, but nobody looks at it any more.
Q: What's `if d > dist[here]: continue` for?
A: Python's heap can't change notes. So old, too long ones stay in there. When one comes out, it's thrown away.
Q: Can you add 10 to every edge so that nothing is negative, and then take Dijkstra?
A: No! Ways with many edges get punished more than ways with few. The shortest way can become a different one.
Q: In A*, what happens with guess = 0? And with a guess that's far too large?
A: With 0 it's exactly Dijkstra. Too large: it becomes quick, but the way found needn't be the shortest.
:::
