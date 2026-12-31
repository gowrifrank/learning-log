# Motion planning: finding a way
> The straight line goes through the shelf. How does a robot find the way around?

::: story The dark cellar
Tara must cross the dark cellar without touching the boxes. She has a long stick. She taps: free. Taps: box! Taps: free. Slowly a tree of free places grows in her head. One branch touches the door. She follows the branch back in her mind, and now she can walk.

She just invented a planning algorithm from 1998. It is called **RRT**.
:::

## The world as the robot feels it: configuration space

You see a table and an arm. The planner sees something else: a space where **each point is one pose of the robot**. For an arm with 2 joints it is a flat map: joint 1 to the right, joint 2 upwards. Obstacles become strange blobs: all poses in which some part of the arm would touch something.

In this space the robot is only a **dot**, and planning is only *draw a line from dot to dot without touching a blob*. This trick, **configuration space** or C-space, is one of the best ideas in robotics.

```python
import numpy as np
L = (0.30, 0.25)
circles = [((0.32, 0.22), 0.07), ((-0.05, 0.40), 0.08)]          # two posts on the table
def touches(q):
    e = np.array([L[0]*np.cos(q[0]), L[0]*np.sin(q[0])])
    h = e + [L[1]*np.cos(q[0]+q[1]), L[1]*np.sin(q[0]+q[1])]
    for a, b in ((np.zeros(2), e), (e, h)):
        for c, r in circles:
            c = np.array(c); d = b - a
            s = np.clip((c - a) @ d / (d @ d), 0, 1)              # the nearest point of the bone
            if np.linalg.norm(a + s * d - c) < r + 0.02: return True
    return False

print("shoulder goes right, 0 to 180 degrees; elbow goes up, -150 to 150; # = touching")
for t2 in range(150, -151, -50):
    print(f"{t2:>5} " + "".join("#" if touches(np.radians([t1, t2])) else "." for t1 in range(0, 181, 6)))
```
```out
shoulder goes right, 0 to 180 degrees; elbow goes up, -150 to 150; # = touching
  150 ......#........................
  100 ###...#######..................
   50 .######....#######.............
    0 ....####......#####............
  -50 .....######.....######.........
 -100 ......#..#######....######.....
 -150 ......#........................
```

This little picture **is** the C-space. Two posts became large blobs, and the way between them is narrow.

## A*: planning on a grid

Cut the map into cells. Start from the start and explore, always the most promising cell first: *way so far + straight distance to the goal*. That is **A\*** (say "A star"). It finds the shortest way. It is wonderful for maps with 2 or 3 dimensions: cars, vacuum cleaners, warehouse robots.

```python
import heapq
def astar(grid, start, goal):
    best, came, queue = {start: 0}, {}, [(0, start)]
    while queue:
        _, cell = heapq.heappop(queue)
        if cell == goal:
            way = [cell]
            while cell in came: cell = came[cell]; way.append(cell)
            return way[::-1]
        for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            n = (cell[0] + dr, cell[1] + dc)
            if not (0 <= n[0] < len(grid) and 0 <= n[1] < len(grid[0])) or grid[n[0]][n[1]] == "#": continue
            cost = best[cell] + 1
            if cost < best.get(n, 1e9):
                best[n], came[n] = cost, cell
                heapq.heappush(queue, (cost + abs(n[0] - goal[0]) + abs(n[1] - goal[1]), n))

room = ["..........",
        ".####.###.",
        ".#......#.",
        ".#.####.#.",
        "...#......"]
way = astar(room, (0, 0), (4, 9))
print("steps:", len(way) - 1)
for r, row in enumerate(room):
    print("".join("o" if (r, c) in way else ch for c, ch in enumerate(row)))
```
```out
steps: 13
oooooooooo
.####.###o
.#......#o
.#.####.#o
...#.....o
```

But for an arm with 7 joints and 100 cells for each joint we would need 100⁷ = 100,000,000,000,000 cells. Impossible. This explosion is the **curse of dimensionality**.

## RRT: grow a tree in the dark

A clever escape: do not look everywhere. **Throw darts.**

1. Throw a random dart into the C-space.
2. Find the nearest point of the tree.
3. Grow a small step from there towards the dart, if it is free.
4. Now and then aim at the goal directly. Repeat until you touch it.

```python
def rrt(start, goal, step=0.12, tries=20_000, seed=3):
    rng = np.random.default_rng(seed)
    nodes, parent = [np.array(start)], [-1]
    for i in range(tries):
        dart = np.array(goal) if rng.random() < 0.1 else rng.uniform([0, -2.6], [np.pi, 2.6])
        near = int(np.argmin([np.linalg.norm(n - dart) for n in nodes]))
        d = dart - nodes[near]
        new = nodes[near] + d / max(np.linalg.norm(d), 1e-9) * min(step, np.linalg.norm(d))
        if touches(new): continue
        nodes.append(new); parent.append(near)
        if np.linalg.norm(new - goal) < 1e-6:
            way, k = [], len(nodes) - 1
            while k != -1: way.append(nodes[k]); k = parent[k]
            return way[::-1], len(nodes)
    return None, len(nodes)

def length(way): return sum(np.linalg.norm(b - a) for a, b in zip(way, way[1:]))
start, goal = np.radians([5, 0]), np.radians([150, 20])
way, size = rrt(start, goal)
print(f"tree of {size} poses, way of {len(way)} poses, length {length(way):.2f} rad")
print(f"straight line would be {np.linalg.norm(goal - start):.2f} rad, but touches: "
      f"{any(touches(start + s * (goal - start)) for s in np.linspace(0, 1, 100))}")
```
```out
tree of 483 poses, way of 73 poses, length 8.48 rad
straight line would be 2.55 rad, but touches: True
```

RRT finds *a* way, not a nice one. It wanders like a goat. So we take **shortcuts**: pick two points of the way, and if the straight line between them is free, throw away everything between.

```python
def free_line(a, b, d=0.02):
    n = max(2, int(np.linalg.norm(b - a) / d))
    return not any(touches(a + s * (b - a)) for s in np.linspace(0, 1, n))
rng = np.random.default_rng(0)
short = list(way)
for _ in range(300):
    if len(short) < 3: break
    i, j = sorted(rng.choice(len(short), 2, replace=False))
    if j - i > 1 and free_line(short[i], short[j]): short = short[:i + 1] + short[j:]
print(f"after shortcuts: {len(short)} poses, length {length(short):.2f} rad")
```
```out
after shortcuts: 6 poses, length 6.88 rad
```

## The family of planners

| Planner | Idea | Good for |
|---|---|---|
| A\*, Dijkstra | search a grid or graph | 2D and 3D maps, roads |
| RRT, RRT-Connect | grow one tree, or two that meet | arms, a quick first answer |
| RRT\* | RRT that keeps improving its tree | when you have time for a shorter way |
| PRM | build a road map once, use it often | the same place, many questions |
| Optimisation (CHOMP, TrajOpt, cuRobo) | begin with a bad path, push it away from obstacles and make it smooth | fast and beautiful moves |

**Optimisation** thinks differently: a path is a rubber band. Obstacles push it away, smoothness pulls it tight. Use the slope (chapter 9) to let it settle. It may get stuck, so start from many different bands at once.

::: nv
**cuRobo** (version 2, "cuRoboV2") does the last row on the GPU: thousands of first guesses, collision checks and smooth trajectories together, typically in tens of milliseconds. **cuMotion** brings this into Isaac ROS and MoveIt 2. The collision check often uses many small **spheres** instead of the exact robot shape, because the distance to a sphere is one subtraction. The world around can come from **nblox**-style distance maps: each place knows how far the nearest wall is.
:::

::: warn What planners forget
The plan is free of collisions *for the map*. If the map is old, or the cup in the hand is not part of the robot model, the real robot hits something. **Attach the held object to the robot model**, add a safety margin, and check again while moving.
:::

::: job
**"RRT or optimisation?"** RRT finds a way even through mazes (it is *probabilistically complete*: with enough time, it finds one if one exists), but the ways are ugly and different each time. Optimisation gives smooth, fast ways, but may stay stuck behind an obstacle. In practice: sample first, optimise after. Then speak about the collision check, because it takes most of the time.
:::

::: can
- I can explain configuration space: one point = one pose.
- I can explain A* and why it fails for 7 joints.
- I can explain RRT with a dark cellar.
- I can explain optimisation with a rubber band.
:::

::: quiz
Q: What does one point in the C-space of a 7-joint arm mean?
A: Seven joint angles, one complete pose of the arm.
Q: Why does RRT sometimes aim directly at the goal?
A: To pull the tree towards the goal. Only random darts would take much longer.
Q: What is the first thing you do with the path of an RRT?
A: Shorten and smooth it, then give it a time plan (trajectory).
Q: What part of planning takes most of the computing time?
A: The collision checks.
Q: Which planner builds a map once and answers many questions?
A: PRM, the probabilistic road map.
:::
