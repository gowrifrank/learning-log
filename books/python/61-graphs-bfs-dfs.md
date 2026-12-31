# Graphs: who's connected with whom
> Towns and rails. Friends and friendships. Web pages and links. All the same picture: dots and lines.

::: story The railway map
On the wall of platform 1 hangs the railway map. Dots are stations, lines are rails. A tourist asks Meera: "Can I get from here to Ooty at all? And how many times do I have to change trains?"

"The first question: just travel on and mark every station you've seen. The second one: ask in **rings**. First all stations one stop away. Then all two stops away. As soon as Ooty turns up, you know the number."

That's this whole chapter. The first way is called **DFS**, the second one **BFS**.
:::

| Word | Means | Example |
|---|---|---|
| **node** | a dot | station, person, web page |
| **edge** | a line | rail, friendship, link |
| **directed** | a one-way street | a link; "follows" |
| **weighted** | the line has a number | kilometres, price |
| **degree** | how many lines at this dot | number of friends |
| **cycle** | you can walk in a circle | roundabout |

A tree (chapter 52) is a graph too: connected, without a cycle, with n − 1 edges for n nodes.

## How do you write it down?

As a dictionary: node → its neighbours. That's called an **adjacency list** and is right in 95% of all cases.

```python
from collections import defaultdict, deque

rails = [("Chennai", "Salem"), ("Salem", "Erode"), ("Erode", "Coimbatore"), ("Erode", "Trichy"),
         ("Trichy", "Madurai"), ("Chennai", "Trichy"), ("Coimbatore", "Ooty"), ("Goa", "Hampi")]
g = defaultdict(list)
for a, b in rails: g[a].append(b); g[b].append(a)              # both directions: it's not a one-way street
print(g["Erode"], len(g))
```
```out
['Salem', 'Coimbatore', 'Trichy'] 9
```

| | Adjacency list | Table n × n (matrix) |
|---|---|---|
| memory | nodes + edges | n² (100,000 nodes: far too much) |
| who are my neighbours? | at once | walk through a whole row |
| is there an edge a–b? | search the list (or use a set) | at once |

## BFS: ring by ring

A **queue** (chapter 47). Take one out at the front, put its new neighbours in at the back. And a set, or better a dictionary, of what you've already seen. Without it you run in circles for ever.

```python
def bfs(g, start):
    dist = {start: 0}; line = deque([start])
    while line:
        here = line.popleft()
        for there in g[here]:
            if there not in dist: dist[there] = dist[here] + 1; line.append(there)
    return dist

print(bfs(g, "Chennai"))
```
```out
{'Chennai': 0, 'Salem': 1, 'Trichy': 1, 'Erode': 2, 'Madurai': 2, 'Coimbatore': 3, 'Ooty': 4}
```

Hampi and Goa are missing: you can't get there from Chennai. And the numbers are certainly the **fewest** stops, because the ring with distance 2 is only opened after ring 1 has been emptied completely.

And the way itself? Remember for each one where you came from, then walk back:

```python
def way(g, start, goal):
    came = {start: None}; line = deque([start])
    while line and goal not in came:
        here = line.popleft()
        for there in g[here]:
            if there not in came: came[there] = here; line.append(there)
    out = []
    while goal is not None and goal in came: out.append(goal); goal = came[goal]
    return out[::-1]

print(" → ".join(way(g, "Chennai", "Ooty")), way(g, "Chennai", "Goa"))
```
```out
Chennai → Salem → Erode → Coimbatore → Ooty []
```

::: warn Mark when putting in, not when taking out
Many beginners write `seen.add(x)` only after `popleft()`. Then the same node gets into the queue many times before it's its turn. It still gives the right result, but on large grids it becomes horribly slow.
:::

## DFS: as deep as you can

Always on, until it's no longer possible, then one step back. As recursion (chapter 49) that's three lines:

```python
def dfs(g, here, seen):
    seen.add(here)
    for there in g[here]:
        if there not in seen: dfs(g, there, seen)
    return seen

print(sorted(dfs(g, "Goa", set())), len(dfs(g, "Chennai", set())))
```
```out
['Goa', 'Hampi'] 7
```

Without recursion: exactly the BFS code, only with a **stack** instead of a queue (`pop()` instead of `popleft()`). One word different, a completely different walk.

| Question | Take |
|---|---|
| fewest steps, nearest exit | **BFS** |
| can I get there? how many groups? | either |
| is there a cycle? in which order? | **DFS** (next chapter) |
| all ways, one after the other | DFS with taking back = backtracking |
| very deep graph (100,000 in a row) | BFS, or DFS with your own stack (Python stops at depth 1,000) |

Both cost **O(nodes + edges)**: every node once, every edge once or twice.

## How many islands?

The most asked graph problem of all. There's no graph in sight! But a **grid** is one: every field is a node, its neighbours are up, down, left, right.

*`#` is land. How many islands?* Walk over all the fields. Whenever you find land that nobody has visited: a new island. Then sink it completely, so that you don't count it again.

```python
def islands(grid):
    land = {(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == "#"}
    sizes = []
    while land:
        line, size = [land.pop()], 0
        while line:
            r, c = line.pop(); size += 1
            for q in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if q in land: land.remove(q); line.append(q)
        sizes.append(size)
    return sorted(sizes)

print(islands(["##..#",
               "#...#",
               "..#..",
               "...##"]))
```
```out
[1, 2, 2, 3]
```

The set `land` is grid and "seen" at the same time: whatever has been visited is taken out.

## Many starts at once

*In the box lie fresh (1) and rotten (2) oranges. Every minute the rot jumps to the neighbours. When are all of them rotten?* Put **all** the rotten ones into the queue at the start. Then the wave runs from all sides at the same time (you know it from chapter 47).

```python
def rot(grid):
    R, C = len(grid), len(grid[0]); g = [row[:] for row in grid]
    line = deque((r, c, 0) for r in range(R) for c in range(C) if g[r][c] == 2); t = 0
    while line:
        r, c, t = line.popleft()
        for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= a < R and 0 <= b < C and g[a][b] == 1: g[a][b] = 2; line.append((a, b, t + 1))
    return -1 if any(1 in row for row in g) else t

print(rot([[2, 1, 1], [1, 1, 0], [0, 1, 1]]), rot([[2, 1, 1], [0, 1, 1], [1, 0, 1]]))
```
```out
4 -1
```

"From every empty field to the nearest exit" works the same way: start at all exits, not at every field.

## The invisible graph

*From "cold" to "warm", changing one letter at a time, always a real word.* The words are nodes; an edge = one letter different. Nobody gives you the edges. You work out the neighbours **when you need them**:

```python
def ladder(a, b, words):
    words = set(words); line = deque([[a]]); words.discard(a)
    while line:
        path = line.popleft(); w = path[-1]
        if w == b: return path
        for i in range(len(w)):
            for c in "abcdefghijklmnopqrstuvwxyz":
                n = w[:i] + c + w[i + 1:]
                if n in words: words.remove(n); line.append(path + [n])

print(ladder("cold", "warm", ["cord", "card", "ward", "warm", "word", "gold", "worm"]))
```
```out
['cold', 'cord', 'word', 'ward', 'warm']
```

This way you can solve sliding puzzles, water jugs, combination locks, a Rubik's cube in few turns: **node = state, edge = move.** As soon as you see a problem like that, half of it is done.

::: tip From both ends
If start and goal are known, search from both sides at the same time until the waves meet. With 10 neighbours per node and distance 6: 10⁶ = 1,000,000 nodes, against 2 · 10³ = 2,000.
:::

## Two colours

*Can you split the guests into two rooms so that nobody sits with their enemy?* Colour the first one red, their enemies blue, their enemies red … If two enemies ever have the same colour: impossible.

```python
def two_rooms(g):
    colour = {}
    for start in g:
        if start in colour: continue
        colour[start] = 0; line = [start]
        while line:
            a = line.pop()
            for b in g[a]:
                if b not in colour: colour[b] = 1 - colour[a]; line.append(b)
                elif colour[b] == colour[a]: return None
    return colour

print(two_rooms({1: [2, 4], 2: [1, 3], 3: [2, 4], 4: [1, 3]}), two_rooms({1: [2, 3], 2: [1, 3], 3: [1, 2]}))
```
```out
{1: 0, 2: 1, 4: 1, 3: 0} None
```

Such a graph is called *bipartite*. It's exactly one that has no cycle of odd length.

::: job In the interview
Say first: "What's a node? What's an edge? Directed? Can there be several separate parts?" Many people forget the last question and only start at a single node.

| Problem | Idea |
|---|---|
| 200 Number of Islands | sink land |
| 695 Max Area of Island | count while sinking |
| 733 Flood Fill | the paint bucket |
| 994 Rotting Oranges | many starts |
| 542 01 Matrix | start at all zeros |
| 133 Clone Graph | dictionary old → new |
| 417 Pacific Atlantic Water Flow | walk **uphill** from both oceans |
| 130 Surrounded Regions | start at the border |
| 785 Is Graph Bipartite? | two colours |
| 127 Word Ladder | invisible graph |
| 752 Open the Lock | node = position of the wheels |
| 1091 Shortest Path in Binary Matrix | BFS with 8 neighbours |
| 815 Bus Routes | node = bus line |
:::

::: can I can …
- [ ] build an adjacency list from a list of edges
- [ ] write BFS with distances by heart
- [ ] say when BFS and when DFS
- [ ] see a grid or a puzzle as a graph
- [ ] explain why "seen" is marked when putting in
:::

::: quiz
Q: Why does BFS find the shortest way (in steps), and DFS doesn't?
A: BFS opens all nodes with distance 1, then all with distance 2 … The first time it sees the goal, no shorter way can exist. DFS runs into the depth and may find a long detour first.
Q: 1,000 nodes, 5,000 edges. How many steps does BFS need, roughly?
A: 1,000 + 2 · 5,000 = about 11,000. Each edge is looked at from both ends.
Q: The edges have different lengths in kilometres. Is BFS still right?
A: No. Few stops doesn't mean few kilometres. You need Dijkstra (chapter 63).
Q: How do you count the groups of friends in a class?
A: Go through all of them. Whoever hasn't been seen yet starts a new BFS or DFS and gets +1. Or union-find in the next chapter.
:::
