# The cheapest net: minimum spanning trees
> Connect everybody, with as little cable as possible. The greedy way is really right here.

::: story Electricity for the festival
Five stalls on the platform need electricity. A cable may go from stall to stall. Raju has measured all the distances. "Every stall must be connected *somehow*, over others is fine. How do I need as little cable as possible?"

Meera thinks: "If there's a circle, one cable is too much. I can take it away and everyone still has power." So the best net has **no circle**: a tree. With 5 stalls, exactly 4 cables.
:::

That's called a **minimum spanning tree** (MST): it *spans* all nodes, and its sum is minimal.

::: warn Not the same as the shortest way
Dijkstra: as short as possible from **one** place to every other. MST: as little cable as possible **altogether**. In the cheapest net, the way between two stalls may be a big detour.
:::

## Kruskal: always the cheapest cable

Sort all cables. Take them one after the other, the cheapest first. If it would close a circle, leave it out. "Are these two already connected?" That's exactly the question for union-find (chapter 62).

```python
def kruskal(n, cables):
    boss = list(range(n))
    def find(x):
        while boss[x] != x: boss[x] = boss[boss[x]]; x = boss[x]
        return x
    net = []
    for metres, a, b in sorted(cables):
        ra, rb = find(a), find(b)
        if ra != rb: boss[ra] = rb; net.append((a, b, metres))
        else: print(f"   {a}-{b} ({metres} m) would be a circle")
        if len(net) == n - 1: break
    return net, sum(m for *_, m in net)

cables = [(4, 0, 1), (1, 1, 2), (3, 0, 2), (7, 1, 3), (5, 2, 3), (2, 3, 4), (6, 2, 4)]
print(kruskal(5, cables))
```
```out
   0-1 (4 m) would be a circle
([(1, 2, 1), (3, 4, 2), (0, 2, 3), (2, 3, 5)], 11)
```

```svg
<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="15">
<g stroke="#8a93a0" stroke-width="2" stroke-dasharray="6 5"><line x1="100" y1="125" x2="250" y2="45"/><line x1="250" y1="45" x2="420" y2="45"/><line x1="250" y1="205" x2="560" y2="140"/></g>
<g stroke="#76b900" stroke-width="6"><line x1="250" y1="45" x2="250" y2="205"/><line x1="100" y1="125" x2="250" y2="205"/><line x1="250" y1="205" x2="420" y2="45"/><line x1="420" y1="45" x2="560" y2="140"/></g>
<g fill="#1d2530" stroke="#76b900" stroke-width="3"><circle cx="100" cy="125" r="21"/><circle cx="250" cy="45" r="21"/><circle cx="250" cy="205" r="21"/><circle cx="420" cy="45" r="21"/><circle cx="560" cy="140" r="21"/></g>
<g fill="#ffffff" text-anchor="middle" font-weight="bold"><text x="100" y="130">0</text><text x="250" y="50">1</text><text x="250" y="210">2</text><text x="420" y="50">3</text><text x="560" y="145">4</text></g>
<g fill="#8a93a0" text-anchor="middle"><text x="165" y="76">4</text><text x="335" y="36">7</text><text x="420" y="190">6</text></g>
<g fill="#76b900" text-anchor="middle" font-weight="bold"><text x="266" y="130">1</text><text x="165" y="182">3</text><text x="350" y="138">5</text><text x="505" y="86">2</text></g>
</svg>
```

Green: the chosen cables, 11 metres. Dashed: left out.

## Prim: the net grows from one point

Start anywhere. Always take the cheapest cable that leads **out** of the net to somebody new. A heap again, almost exactly Dijkstra. The one difference: in the heap stands the length of **this one cable**, not the whole way from the start.

```python
import heapq
from collections import defaultdict

def prim(n, cables):
    g = defaultdict(list)
    for m, a, b in cables: g[a].append((m, b)); g[b].append((m, a))
    inside, heap, total = set(), [(0, 0)], 0
    while heap and len(inside) < n:
        m, a = heapq.heappop(heap)
        if a in inside: continue
        inside.add(a); total += m
        for edge in g[a]:
            if edge[1] not in inside: heapq.heappush(heap, edge)
    return total if len(inside) == n else None                 # None: somebody can't be reached

print(prim(5, cables))
```
```out
11
```

The same 11. If several nets are equally cheap, the two may choose different cables, but never a different sum.

| | Kruskal | Prim |
|---|---|---|
| idea | cheapest cable of all | cheapest cable out of the net |
| tool | sorting + union-find | heap |
| cost | E log E | E log V |
| good for | few edges, a list of edges | many edges, adjacency list |
| stop earlier | leave out the most expensive k − 1 cables → k groups | – |

## Why is greedy right here?

The **cut**: divide the stalls into any two groups. At least one cable must lead across. Then the cheapest one that leads across is always safe:

Suppose the best net uses a dearer one instead. Put the cheap one in as well: now there's a circle, and it crosses the cut a second time. Take the dearer one out there. Still everyone connected, and cheaper (or the same). So nothing was lost by taking the cheap one. That's the exchange proof from chapter 57.

## Points on a map: every pair is a cable

*n points, the cable between two costs |x₁ − x₂| + |y₁ − y₂|.* With 1,000 points that's 499,500 cables. Prim without a heap, with a simple list "how far is each one from the net", is best then: O(n²).

```python
def connect(points):
    n, far, total = len(points), {i: float("inf") for i in range(len(points))}, 0
    here = 0; del far[0]
    while far:
        for i in far: far[i] = min(far[i], abs(points[i][0] - points[here][0]) + abs(points[i][1] - points[here][1]))
        here = min(far, key=far.get); total += far.pop(here)
    return total

print(connect([(0, 0), (2, 2), (3, 10), (5, 2), (7, 0)]))
```
```out
20
```

## The trick with the well

*Every house can dig its own well (cost w) or lay a pipe to another house. Everyone needs water. As cheap as possible?*

It looks like something completely new. But invent a node **0 = "the ground water"**. A well is then simply a pipe to node 0. And now it's an ordinary MST:

```python
def water(wells, pipes):
    return prim(len(wells) + 1, [(w, 0, i + 1) for i, w in enumerate(wells)] + [(m, a, b) for a, b, m in pipes])

print(water([1, 2, 2], [(1, 2, 1), (2, 3, 1)]))
```
```out
3
```

House 1 digs (1), two pipes (1 + 1): 3.

::: key An invented node
"Each one either alone or together with others" is very often solved by an extra node. Remember this trick. It turns many hard problems into known ones.
:::

## Where does it occur?

- Power, water and fibre networks (that's what Otakar Borůvka invented it for in 1926: electricity for Moravia)
- **Forming groups:** build the MST and leave out the k − 1 longest edges: k clusters
- Dividing pictures into regions
- An estimate for the travelling salesperson: the MST is never longer than the best round trip

::: job In the interview
Key words: "connect **all**", "minimum total cost", "everyone reachable".

| Problem | Idea |
|---|---|
| 1584 Min Cost to Connect All Points | Prim with a list |
| 1135 Connecting Cities With Minimum Cost | Kruskal |
| 1168 Optimize Water Distribution in a Village | invented node |
| 1489 Critical and Pseudo-Critical Edges | force an edge, leave one out |
| 1579 Remove Max Number of Edges | union-find, first the edges both can use |

Say: "This is a minimum spanning tree. I'll take Kruskal, because I already have a list of edges."
:::

::: can I can …
- [ ] say in one sentence what an MST is, and how it differs from the shortest way
- [ ] write Kruskal with union-find
- [ ] change one line in Dijkstra so that it becomes Prim
- [ ] explain the trick with the invented node
:::

::: quiz
Q: 8 towns. How many cables does the cheapest net have?
A: 7. Fewer can't connect all, more would contain a circle.
Q: All prices double. Does the best net change?
A: No. The order of the cables stays the same, so Kruskal takes the same ones. The sum doubles.
Q: Are negative costs a problem for Kruskal?
A: No. Only the order matters. (Dijkstra, on the other hand, breaks down.)
Q: How do you make 3 groups out of a finished MST?
A: Leave out its 2 longest edges. Each one cut makes one more part.
:::
