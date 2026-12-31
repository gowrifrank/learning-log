# Robots that work indoors: from vacuum cleaner to warehouse
> The robots you already meet every day. Cover a floor, share a narrow aisle, and never block the door.

::: story The market hall at five in the morning
Grandmother takes Tara to the wholesale vegetable market. Forty porters with handcarts run through narrow lanes, and nobody crashes.

"Who is the boss of all this?" asks Tara.

"There is a man at the gate. He says which cart goes to which shop. But *nobody* tells the porters how to step aside. They have a rule: the loaded cart goes first, the empty one waits at the corner."

One boss who gives out the jobs, and one simple rule for the lanes. A robot warehouse with a thousand robots works in the same way.
:::

## Four families

| Family | What it does | How it finds its way |
|---|---|---|
| **AGV** (automated guided vehicle) | follows a line, a wire or magnets in the floor | the floor tells it |
| **AMR** (autonomous mobile robot) | drives freely, goes round a pallet | lidar and cameras, map, localisation (chapter 25) |
| **Shelf carriers** | drive *under* a shelf, lift it, bring it to a person | small codes on the floor, one every metre |
| **Mobile manipulators** | an arm on wheels: drives there and picks up | all of the above plus chapters 17 to 19 |

An AGV stops in front of a forgotten box and waits for a person. An AMR drives around it. That is the whole difference, and it took thirty years.

## The humble vacuum cleaner

The first robot in most homes has an interesting problem: it must touch **every** place, not just reach one goal. This is called **coverage**.

The old way: drive straight, bump, turn by a random angle. The new way: make a map and drive in rows, like a farmer with a plough. How much does the map help?

```python
import numpy as np
W, H = 30, 20                                        # a room of 6 m x 4 m in squares of 20 cm
sofa = {(x, y) for x in range(10, 16) for y in range(8, 12)}
free = {(x, y) for x in range(W) for y in range(H)} - sofa

def bounce(steps, seed):
    rng = np.random.default_rng(seed)
    p, a, seen = np.array([1.0, 1.0]), 0.7, set()
    for _ in range(steps):
        q = p + [np.cos(a), np.sin(a)]
        if (int(np.floor(q[0])), int(np.floor(q[1]))) in free: p = q
        else: a = rng.uniform(0, 2 * np.pi)          # bumped: new random direction
        seen.add((int(p[0]), int(p[1])))
    return len(seen) / len(free)

def rows():
    path = []
    for y in range(H):                               # like a plough: right, left, right ...
        line = [(x, y) for x in range(W) if (x, y) in free]
        path += line if y % 2 == 0 else line[::-1]
    return path

path = rows()
drive = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(path, path[1:]))
print("rows:  ", len(free), "squares,", drive, "steps, 100% clean")
for k in (1, 2, 4, 8):
    print(f"bounce: {k} x as long  {100 * np.mean([bounce(k * drive, s) for s in range(20)]):5.1f}% clean")
```
```out
rows:   576 squares, 599 steps, 100% clean
bounce: 1 x as long   57.0% clean
bounce: 2 x as long   81.9% clean
bounce: 4 x as long   96.6% clean
bounce: 8 x as long   99.9% clean
```

The last few per cent are the expensive ones: the random robot visits the middle again and again and rarely finds the corner behind the sofa. A map pays for itself in one evening.

## Two robots, one narrow aisle

Now many robots in one hall. The path of one robot is easy (A*, chapter 18). The trouble begins when two paths cross at the *same time*. The trick: plan in **space and time**. A square is not "free" or "blocked", it is "free at second 7".

Robot 1 plans first and *reserves* its squares. Robot 2 plans around the reservations, and it has one more move: **wait**.

```python
import heapq
hall = ["#########",
        "#A.....B#",
        "#####.###",
        "#########"]                                  # one aisle with one small bay
wall = {(x, y) for y, r in enumerate(hall) for x, c in enumerate(r) if c == "#"}

def plan(start, goal, taken, longest=30):
    todo, seen = [(0, 0, start, (start,))], set()
    while todo:
        _, t, p, path = heapq.heappop(todo)
        if p == goal and all((goal, s) not in taken for s in range(t, longest)): return path
        if (p, t) in seen or t >= longest: continue
        seen.add((p, t))
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (p[0] + dx, p[1] + dy)
            if q in wall or (q, t + 1) in taken or (p, q, t) in taken: continue
            guess = abs(q[0] - goal[0]) + abs(q[1] - goal[1])
            heapq.heappush(todo, (t + 1 + guess, t + 1, q, path + (q,)))

def reserve(path, longest=30):
    full = list(path) + [path[-1]] * (longest - len(path) + 1)
    return {(p, t) for t, p in enumerate(full)} | {(b, a, t) for t, (a, b) in enumerate(zip(full, full[1:]))}

A, B = (1, 1), (7, 1)
one = plan(A, B, set())
two = plan(B, A, reserve(one))
print("robot 1:", len(one) - 1, "steps")
print("robot 2:", len(two) - 1, "steps")
for t in range(len(two)):
    p, q = one[min(t, len(one) - 1)], two[t]
    print(t, "".join("1" if (x, 1) == p else "2" if (x, 1) == q else "." for x in range(1, 8)), "  bay: 2" if q == (5, 2) else "")
```
```out
robot 1: 6 steps
robot 2: 9 steps
0 1.....2
1 .1...2.
2 ..1.2..
3 ...12..
4 ....1..   bay: 2
5 ....21.
6 ...2..1
7 ..2...1
8 .2....1
9 2.....1
```

Look at the little film: robot 2 drives to the bay, steps aside, lets robot 1 pass, and goes on. Nobody programmed "step aside". It fell out of the search.

This is called **prioritised planning**. It is simple and quick, but not perfect: robot 1 never helps robot 2. Move the bay one square to the left and run it again: now robot 2 comes too late to the bay and finds *no way at all*, although the two would only have to be polite to each other. Better methods have names such as *conflict-based search*: plan everybody alone, find the first crash, forbid it once for the one and once for the other, and try both.

::: warn Deadlock
Four robots stand at a crossing, each waits for the next one. Nobody moves until a person comes. Every fleet needs a rule against it: one-way lanes, reservations for the *whole* crossing, or a priority that changes after some waiting.
:::

## Who gives out the jobs?

The software above the robots is the **fleet manager**. It decides who gets which job, who charges when, and which lanes are closed.

```layers
Warehouse software | what must leave the house today
Fleet manager | which robot, which lane, who charges now
Robot's own navigation | around this pallet, now
Safety scanner | stop, no discussion
```

Robots of five makers in one hall need a common language. In Europe one is [VDA 5050](https://github.com/VDA5050/VDA5050), an open standard: the fleet manager sends an *order* (a list of places and roads) and the robot answers with its *state* (position, battery, load, errors), as JSON messages over MQTT.

## The arm on wheels

A mobile manipulator joins two worlds, and the errors add up:

| Part | Typical error |
|---|---|
| The base thinks it stands at the shelf | 1 to 5 cm |
| The arm itself | 0.1 mm |
| The camera at the hand | 1 to 5 mm |

So nobody trusts the base. The recipe: drive roughly there, **look again** with the camera at the hand, then grip. With whole-body control (chapter 16) base and arm move *together*, as you do when you take a cup from a table while walking past.

## The home is harder than the factory

| Warehouse | Home |
|---|---|
| flat floor, clear lanes | carpets, cables, socks, a sleeping cat |
| the same boxes every day | ten thousand different things |
| trained staff in safety shoes | grandfather and a two-year-old |
| a technician in the house | nobody reads the manual |
| 16 hours of work a day pay the price | 30 minutes a day |

That is why robots came to warehouses first. The home needs everything from this book at once, and cheaply.

::: key Words that experts use
- **Cobot:** an arm that may work without a fence if the whole task was checked. **AMR:** a mobile robot that finds its own way; an **AGV** follows a line or fixed track.
:::

::: nv
A whole warehouse with its fleet can be built as a digital twin before the first robot is bought (chapter 50). For driving robots Isaac ROS offers visual odometry, 3D maps of the surroundings for Nav2 and a client for VDA 5050 missions (chapter 45).
:::

::: try Be the fleet
Draw a hall with two lanes and one crossing on paper. Take four coins as robots, each with its own goal. Move all four one square per turn. Now make a rule so short that a friend can play it without asking. Test it with six coins.
:::

::: job
**"Our 50 robots are slower together than 30 were. Why?"** Think of traffic, not of robots: crossings are full, robots wait for each other, charging happens at the same time. Measure first: how many seconds per hour does a robot wait, and *where*? Draw a heat map. Then: one-way lanes, more places to wait, spreading out the charging, better job assignment (chapter 65). A faster robot does not help in a traffic jam.
:::

::: can
- I can explain the difference between AGV and AMR.
- I can explain coverage, and why rows beat random.
- I can explain planning in space *and* time with two robots and a bay.
- I can name what a fleet manager does and what the robot does itself.
:::

::: quiz
Q: Why is "wait" an important move when planning for many robots?
A: The square ahead may be taken only for a moment. Waiting one second is often shorter than any way around.
Q: What is a deadlock?
A: Robots wait for each other in a circle, so none can ever move.
Q: Why does a mobile manipulator look again before it grips?
A: Its base may be centimetres away from where it thinks it is. The arm is exact, but only relative to its own base.
Q: Two robots swap places in one step. No square is used twice at the same time. Why is it still a crash?
A: They would drive through each other. The planner must also reserve the *way between* two squares, in the opposite direction.
:::
