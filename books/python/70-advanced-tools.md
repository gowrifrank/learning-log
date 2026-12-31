# The expert's toolbox: sparse tables, ancestors, circles, flows and hulls
> Five tools you'll rarely need. But when you need one, nothing else will do.

::: story The cupboard at the very back
Behind the stall is a cupboard that Raju opens perhaps twice a year. Inside: a tin cutter, a glass drill, a very long rope. "Why do you keep all that?" asks Meera.

"Because on the day you need a glass drill, a hammer doesn't help. You don't have to be good with it. You have to know **that it exists**, what it looks like, and in which drawer it is."
:::

Read this chapter like that. Understand the **picture** behind each tool and the sentence that tells you when to take it. You can look up the code.

| Tool | The sentence that calls for it |
|---|---|
| sparse table | "smallest number between l and r", very often, nothing changes |
| binary lifting | "k steps up", "the first common ancestor", very often |
| strongly connected components | "who can reach whom **and back**?" |
| bridges | "which single cable must not break?" |
| flow and matching | "how much fits through?", "who works with whom?" |
| convex hull | "stretch a rubber band around all the points" |

## Sparse table: two boxes that may overlap

The minimum of any piece, without changes. A segment tree (chapter 68) needs log n. It works in **O(1)**.

The trick: prepare the minimum of every piece whose length is a power of two (1, 2, 4, 8 …). Any piece can be covered by **two** of these. They may overlap, because looking at a number twice doesn't change a minimum.

```array
5 2 8 6 3 7 9 4 | 1,2,3,4,5,6 | l=1 r=6
```

Positions 1 to 6: the four from 1 (2 8 6 3) and the four up to 6 (6 3 7 9). Minimum of both: 2.

```python
class Sparse:
    def __init__(self, a, pick=min):
        self.rows, self.pick, size = [list(a)], pick, 1
        while 2 * size <= len(a):
            old = self.rows[-1]
            self.rows.append([pick(old[i], old[i + size]) for i in range(len(old) - size)])
            size *= 2
    def ask(self, l, r):                                       # l and r are both included
        k = (r - l + 1).bit_length() - 1
        return self.pick(self.rows[k][l], self.rows[k][r - (1 << k) + 1])

s = Sparse([5, 2, 8, 6, 3, 7, 9, 4])
print(s.rows[1], s.rows[2], s.ask(1, 6), s.ask(4, 7))
```
```out
[2, 2, 6, 3, 3, 7, 4] [2, 2, 3, 3, 3] 2 3
```

Building: n log n. It works for min, max, "and", "or" and the greatest common divisor. **Not** for sums: there, twice would be counted twice.

## Binary lifting: climbing the tree in giant steps

*"Who is my ancestor 1,000 generations up?"* Going up one by one: 1,000 steps. Better: every node remembers its ancestors 1, 2, 4, 8, 16 … steps up. 1,000 = 512 + 256 + 128 + 64 + 32 + 8, that's six jumps. The bits (chapter 59) tell you which.

The table is easy: *8 up* is *4 up, and from there 4 up again*.

```python
class Ancestors:
    def __init__(self, parent):                                # parent[0] = 0 is the root, parents come before their children
        n = len(parent); self.depth = [0] * n
        for v in range(1, n): self.depth[v] = self.depth[parent[v]] + 1
        self.up = [parent]
        for _ in range(max(self.depth).bit_length()): self.up.append([self.up[-1][p] for p in self.up[-1]])
    def climb(self, v, k):
        k = min(k, self.depth[v])                              # nobody lives above the root
        for j, row in enumerate(self.up):
            if k >> j & 1: v = row[v]
        return v
    def common(self, a, b):                                    # the lowest common ancestor
        if self.depth[a] < self.depth[b]: a, b = b, a
        a = self.climb(a, self.depth[a] - self.depth[b])       # first both to the same height
        if a == b: return a
        for row in reversed(self.up):                          # large jumps first, as long as they stay apart
            if row[a] != row[b]: a, b = row[a], row[b]
        return self.up[0][a]

t = Ancestors([0, 0, 0, 1, 1, 2, 3, 3])
print(t.climb(7, 2), t.common(7, 4), t.common(6, 5), t.common(3, 7))
```
```out
1 1 0 3
```

```tree
0 1 2 3 4 5 _ 6 7 | 7,4,1
```

And as a gift: the **distance** between two nodes of a tree is `depth[a] + depth[b] − 2 · depth[common]`.

## Circles in one-way streets: strongly connected components

In a graph with arrows, a group belongs together if everyone can reach everyone else, **there and back**. Think of web pages: from which pages do I get back again?

**Kosaraju's** idea takes two walks:
1. Walk through all nodes (DFS) and write down each node when you're *finished* with it.
2. Turn all arrows around. Walk again, starting with the one finished **last**. Everything you reach now is one group.

```python
def groups(n, arrows):
    there, back = [[] for _ in range(n)], [[] for _ in range(n)]
    for a, b in arrows: there[a].append(b); back[b].append(a)
    def walk(start, ways, seen):                               # DFS without recursion, returns the nodes in finishing order
        out, stack = [], [(start, iter(ways[start]))]; seen.add(start)
        while stack:
            v, rest = stack[-1]
            w = next((w for w in rest if w not in seen), None)
            if w is None: out.append(v); stack.pop()
            else: seen.add(w); stack.append((w, iter(ways[w])))
        return out
    seen, order = set(), []
    for v in range(n):
        if v not in seen: order += walk(v, there, seen)
    seen, result = set(), []
    for v in reversed(order):
        if v not in seen: result.append(sorted(walk(v, back, seen)))
    return result

print(groups(7, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 3), (5, 6)]))
```
```out
[[0, 1, 2], [3, 4, 5], [6]]
```

If you squeeze each group into one node, there are no more circles. You have a graph that can be put in order (chapter 62), and you can do dynamic programming on it.

## Bridges: which cable must not break?

*LeetCode 1192.* A **bridge** is a connection without which the net falls into two pieces. During the DFS give each node a number (when was it discovered?). And remember: how far **back up** can I get from here on another way? If nobody below the child finds a way back to me or above me, the connection to this child is a bridge.

```python
def bridges(n, edges):
    near = [[] for _ in range(n)]
    for a, b in edges: near[a].append(b); near[b].append(a)
    when, out = {}, []
    def visit(v, parent):
        when[v] = high = len(when)
        for w in near[v]:
            if w == parent: continue
            if w in when: high = min(high, when[w])            # a second way back up
            else:
                h = visit(w, v)
                if h > when[v]: out.append((v, w))             # nobody below w gets back to v or above
                high = min(high, h)
        return high
    for v in range(n):
        if v not in when: visit(v, None)
    return out

print(bridges(6, [(0, 1), (1, 2), (2, 0), (1, 3), (3, 4), (4, 5), (5, 3)]))
```
```out
[(1, 3)]
```

The recursion goes as deep as the longest path. With large inputs, think of the limit (chapter 49).

## Flow: how much water fits through?

Pipes of different thickness lead from a spring to a tank. How many litres per second arrive at most?

**Ford-Fulkerson:** find any way with free space. Send through as much as fits. Repeat until there's no way left. The clever part: for everything you send, also open a way **back**. So a later way may *undo* an earlier bad decision.

```python
from collections import deque, defaultdict

def flow(pipes, start, goal):
    free = defaultdict(lambda: defaultdict(int))
    for a, b, litres in pipes: free[a][b] += litres; free[b][a] += 0
    total = 0
    while True:
        came, wave = {start: None}, deque([start])             # the shortest way with free space: BFS
        while wave and goal not in came:
            v = wave.popleft()
            for w, f in free[v].items():
                if f and w not in came: came[w] = v; wave.append(w)
        if goal not in came: return total, set(came)
        way, w = [], goal
        while came[w] is not None: way.append((came[w], w)); w = came[w]
        fits = min(free[a][b] for a, b in way)
        for a, b in way: free[a][b] -= fits; free[b][a] += fits
        total += fits

pipes = [("spring", "A", 10), ("spring", "B", 5), ("A", "B", 15), ("A", "tank", 4), ("B", "tank", 9)]
total, side = flow(pipes, "spring", "tank")
print(total, sorted(side))
```
```out
13 ['A', 'B', 'spring']
```

The second result is just as interesting. When nothing more fits through, look at who can still be reached from the spring. The pipes leading **out of** this group are the bottleneck. The famous theorem: **maximum flow = minimum cut.** The strongest stream is exactly as strong as the narrowest place.

::: tip It's almost never called "flow"
In problems it says: *give the helpers jobs*, *how many trains get through*, *cut the net with as few cuts as possible*, *separate the picture into front and back*. That's what makes it hard: seeing it.
:::

## Matching: who takes which job?

Every helper can do some of the jobs. Each may do one, and each job needs only one helper. How many jobs get done? A small special case of flow, and short enough to know by heart:

```python
def match(can):                                                # can[helper] = list of possible jobs
    who = {}                                                   # job -> helper
    def find(h, asked):
        for job in can[h]:
            if job in asked: continue
            asked.add(job)
            if job not in who or find(who[job], asked):        # free, or its helper finds something else
                who[job] = h
                return True
        return False
    done = sum(find(h, set()) for h in can)
    return done, who

print(match({"Asha": ["tea", "till"], "Bilal": ["tea"], "Chen": ["till", "samosa"], "Devi": ["samosa"]}))
```
```out
(3, {'tea': 'Bilal', 'till': 'Asha', 'samosa': 'Chen'})
```

Four helpers, three jobs: three is the most. Note the line in the middle: "Bilal needs the tea? Then I ask Asha whether she could do something else." That's exactly the way back from the flow.

## The convex hull: a rubber band around nails

Hammer nails into a board and stretch a rubber band around them. Which nails does it touch?

Sort the points from left to right. Go along and always look at the last three: does the way turn **left**? Good. If it turns right (or goes straight on), the middle one lies inside: throw it out. The cross product (chapter 60) tells you the turn. Once for the lower side, once for the upper side.

```python
def hull(points):
    pts = sorted(set(points))
    def turn(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    def side(row):
        out = []
        for p in row:
            while len(out) > 1 and turn(out[-2], out[-1], p) <= 0: out.pop()
            out.append(p)
        return out[:-1]
    return side(pts) + side(pts[::-1])

nails = [(0, 0), (4, 0), (5, 3), (2, 5), (0, 4), (2, 2), (3, 1), (1, 3)]
print(hull(nails))
```
```out
[(0, 0), (4, 0), (5, 3), (2, 5), (0, 4)]
```

```svg
<svg viewBox="0 0 320 210" width="320" height="210"><g transform="translate(60,185) scale(34,-34)"><polygon points="0,0 4,0 5,3 2,5 0,4" fill="#76b90022" stroke="#76b900" stroke-width=".07"/><g fill="#38d5e8"><circle cx="2" cy="2" r=".13"/><circle cx="3" cy="1" r=".13"/><circle cx="1" cy="3" r=".13"/></g><g fill="#ffc53d"><circle cx="0" cy="0" r=".16"/><circle cx="4" cy="0" r=".16"/><circle cx="5" cy="3" r=".16"/><circle cx="2" cy="5" r=".16"/><circle cx="0" cy="4" r=".16"/></g></g></svg>
```

n log n for the sorting, and then each point goes in once and out at most once. In robotics it's everywhere: a robot that stands still doesn't fall as long as its centre of mass is above the convex hull of its feet, and collision checkers wrap complicated parts in hulls.

## Which tool, what does it cost?

| Tool | Build | Per question |
|---|---|---|
| sparse table | n log n | 1 |
| binary lifting | n log n | log n |
| strongly connected groups | n + m | – |
| bridges | n + m | – |
| flow (with BFS) | – | n · m² at worst, mostly far less |
| matching | – | n · m |
| convex hull | – | n log n |

::: job In the interview
In a normal interview you'll almost never have to write these. It's enough to say: "This is a matching problem, I'd use augmenting paths." The exceptions are 236 (without preparation, chapter 52) and 1192.

| Problem | Tool |
|---|---|
| 1483 Kth Ancestor of a Tree Node | binary lifting |
| 1192 Critical Connections in a Network | bridges |
| 587 Erect the Fence | convex hull (keep the points on the edge, too) |
| 1349 Maximum Students Taking Exam | matching or bitmask |
| 802 Find Eventual Safe States | circles in a graph with arrows |
| 239 Sliding Window Maximum | a sparse table works, a deque is better (chapter 47) |
| 2846 Minimum Edge Weight Equilibrium Queries | lowest common ancestor |
:::

::: can I can …
- say for each of the six tools the sentence that calls for it
- explain why the two boxes of a sparse table may overlap for min but not for sums
- jump 13 steps up with only three jumps
- explain what the way back is good for in a flow
:::

::: quiz
Q: Which jumps make 13 steps up?
A: 8 + 4 + 1. In binary 13 is 1101.
Q: Is there a bridge in a circle of five nodes?
A: No. If any connection breaks, you can go round the other way.
Q: In matching Asha has tea, and Bilal can only do tea. What happens?
A: Bilal asks for tea, so Asha looks for something else. If she finds something, both have a job.
Q: Which points does the rubber band touch if all the nails are in one straight line?
A: Only the two outermost ones.
Q: The greatest flow is 13. How strong are the pipes you have to cut at least to stop everything?
A: Together exactly 13. Maximum flow = minimum cut.
:::
