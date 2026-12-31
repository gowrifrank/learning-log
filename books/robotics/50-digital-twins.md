# Digital twins: the factory that exists twice
> Break it on Monday in the computer, so that it runs on Friday in the hall.

::: story The model railway
Grandfather has a model railway in the cellar. Before he glues a new track, he lays it down loosely and lets the longest train go round. It falls off at the curve beside the mountain.

"Good," says he.

"Good? It fell!"

"It fell *here*. Now I know that the curve is too tight, and I have not yet touched the glue."
:::

## Three words that are often mixed up

| Word | Connection to the real thing | Example |
|---|---|---|
| **Digital model** | none | a 3D drawing of a hall |
| **Digital shadow** | real → computer | the drawing shows live which machine is running |
| **Digital twin** | both ways | the computer finds a better plan, and the hall works with it |

In sales talk everything is a "twin". Ask: *Which data flow, how often, in which direction, and who decides with them?*

## What is it good for?

1. **Before building:** Does everything fit? Can a person reach the emergency stop? Where will the queue be?
2. **Before changing:** What happens with a second robot? With night shift? With a new product?
3. **For teaching robots:** a place to practise that looks and behaves like the real one.
4. **While running:** What will break next week? Why was yesterday slow?

You do not need beautiful 3D for all of this. The most valuable twin is sometimes forty lines long. Here is a line with three stations; each one breaks down now and then. The boss wants to buy a faster robot for station A. Is that wise?

```python
import numpy as np
def line(speed, buffer, hours=400, seed=0):
    """speed: seconds per part of station A, B, C. Each station fails now and then. buffer: places between the stations."""
    rng = np.random.default_rng(seed); T = int(hours * 3600 / 10)            # one step = 10 seconds
    left, broken, wait, out = np.zeros(3), np.zeros(3), np.zeros(2), 0
    busy = np.zeros(3); holds = [False] * 3
    for _ in range(T):
        for s in (2, 1, 0):                                                    # from the end to the beginning
            if broken[s] > 0: broken[s] -= 10; continue
            if rng.random() < 10 / 3600 / 2: broken[s] = rng.exponential(420)  # every 2 hours, for about 7 minutes
            if holds[s] and left[s] <= 0:                                      # the part is ready: is there a place for it?
                if s == 2: out += 1; holds[s] = False
                elif wait[s] < buffer: wait[s] += 1; holds[s] = False
            if not holds[s]:
                if s == 0: holds[s], left[s] = True, speed[s]
                elif wait[s - 1] > 0: wait[s - 1] -= 1; holds[s], left[s] = True, speed[s]
            if holds[s] and left[s] > 0: left[s] -= 10; busy[s] += 1
    return out / hours, busy / T
for name, speed, buffer in (("today", (50, 60, 50), 2), ("faster robot at A", (30, 60, 50), 2),
                            ("faster robot at B", (50, 50, 50), 2), ("only more room for waiting parts", (50, 60, 50), 12)):
    parts, busy = line(speed, buffer)
    print(f"{name:34s} {parts:5.1f} parts per hour   busy: " + "  ".join(f"{s} {100 * b:3.0f}%" for s, b in zip("ABC", busy)))
```
```out
today                               51.6 parts per hour   busy: A  72%  B  86%  C  72%
faster robot at A                   51.7 parts per hour   busy: A  43%  B  86%  C  72%
faster robot at B                   61.0 parts per hour   busy: A  85%  B  85%  C  85%
only more room for waiting parts    55.0 parts per hour   busy: A  76%  B  92%  C  76%
```

The faster robot at A brings almost nothing: it only waits more quickly. Station B is the **bottleneck**. And look at the last line: a few cheap shelves between the stations already bring a third of what an expensive robot at B brings, because a short stop at one place no longer stops the others.

**This is the job of a digital twin: to make expensive opinions cheap to test.**

## When a picture is needed

If robots with cameras drive through the hall, the twin must *look* right as well. NVIDIA's plan for whole fleets is called **Mega**, an Omniverse *blueprint* (a tested recipe with sample code), [announced in January 2025](https://blogs.nvidia.com/blog/mega-omniverse-blueprint/):

```flow
The hall as OpenUSD | building, shelves, machines, people
World simulator | moves everything, keeps the common state
Sensor simulation | draws what each robot's cameras and lidars would see
The robots' real brains | the same software as on the real robot, often in Isaac ROS
Fleet manager | the same software as in the real hall
~ their commands move the robots in the simulated hall
```

The point is in lines four and five: **the real software runs, only the world is simulated.** It does not know that it is in a dream. The logistics company KION and the consultants Accenture were the first users.

## Where do the 3D things come from?

- **CAD from the machine makers.** Exact, but a million screws too heavy. Remove what nobody sees.
- **A laser scan** of the hall. True to the present, but only a cloud of points.
- **Photos → Gaussian splats** (chapter 22). Looks wonderful, has no mass and no separate parts.
- **Libraries** with finished, tested things.

And here comes the most common disappointment of all twins: the shelf looks perfect, and the robot drives *through* it.

## SimReady: things that also behave right

[SimReady](https://docs.omniverse.nvidia.com/simready/latest/overview.html) is a set of rules on top of OpenUSD for things that are ready to be simulated: correct size, a collision shape, mass, friction, names and labels, and tests that prove it. A small tester of your own finds most mistakes:

```python
DENSITY = {"cardboard box": (30, 400), "steel shelf": (100, 8000), "plastic crate": (50, 1000), "wood pallet": (100, 700)}   # kg per m³, of the outer box
def check(a):
    x, y, z = a["size_m"]; volume = x * y * z; mistakes = []
    if max(a["size_m"]) > 50: mistakes.append(f"{max(a['size_m']):.0f} m long: forgotten to change millimetres into metres?")
    elif max(a["size_m"]) < .01: mistakes.append("smaller than a pea: units?")
    if not a.get("collider"): mistakes.append("no collision shape: robots drive through it")
    if a.get("mass") is None: mistakes.append("no mass: the engine will invent one")
    elif max(a["size_m"]) <= 50:
        lo, hi = DENSITY[a["kind"]]; d = a["mass"] / volume
        if not lo <= d <= hi: mistakes.append(f"{d:,.0f} kg per m³ is impossible for a {a['kind']}")
    if a.get("up", "Z") != "Z": mistakes.append("lies on its side (Y is up)")
    if not a.get("label"): mistakes.append("no label: invisible for training data")
    return mistakes or ["ready"]
for a in ({"name": "box_01", "kind": "cardboard box", "size_m": (.4, .3, .3), "mass": 4.0, "collider": True, "label": "box"},
          {"name": "shelf_A", "kind": "steel shelf", "size_m": (2700., 1100., 4000.), "mass": 180, "collider": True, "label": "shelf"},
          {"name": "crate_7", "kind": "plastic crate", "size_m": (.6, .4, .3), "mass": 900, "collider": False, "label": "crate"},
          {"name": "pallet", "kind": "wood pallet", "size_m": (1.2, .8, .144), "mass": 25, "collider": True, "up": "Y"}):
    print(f"{a['name']:8s}", "; ".join(check(a)))
```
```out
box_01   ready
shelf_A  4000 m long: forgotten to change millimetres into metres?
crate_7  no collision shape: robots drive through it; 12,500 kg per m³ is impossible for a plastic crate
pallet   lies on its side (Y is up); no label: invisible for training data
```

## How to begin a twin project

1. **One question.** "Can we do 20% more without a new hall?" Not: "We want a twin."
2. **One corner**, not the whole factory.
3. **The simplest model** that can answer it. Boxes first, beauty later.
4. **Compare with yesterday.** Feed in last week's real orders. Does the twin give last week's real result? If not, nobody should believe its forecast.
5. **Then the change.** Then the decision. Then measure in reality whether it was right.

Step 4 is called **validation**. It is the step that gets left out most often, and the only one that makes a twin more than a film.

::: warn Twins get old
In the third month somebody moves a shelf by 80 cm and tells nobody. The twin still shows the old place. A twin without a person or a sensor that keeps it up to date is a photograph.
:::

::: key Words that experts use
- **Takt time:** the beat in which a finished part must leave the line. 480 minutes and 960 parts: one part each 30 seconds. Each station must be quicker than the takt.
- **OEE** (overall equipment effectiveness): share of time running × speed × good parts. 90% × 95% × 99% gives 85%, which is considered very good.
- **Gaussian splatting:** a scan made of millions of small coloured clouds. It looks wonderful from every side, but it needs separate collision shapes before a robot can bump into it.
:::

::: nv
The bricks: **OpenUSD** (the common language, chapter 38), **Omniverse libraries** (rendering, physics, storage, chapter 39), **Isaac Sim** (robots and sensors), **Mega** (fleets), **SimReady** (things that behave), and *cuOpt*, a GPU program for routes and schedules. Makers of planning software build these bricks into their own products. So you may use Omniverse one day without seeing its name.
:::

::: job
**"A customer wants a digital twin of a warehouse. First meeting. What do you ask?"** Which decision shall it help with? What does a wrong decision cost? Which data exist (plans, orders, machine logs), and how good are they? Who will keep it up to date? Which robots and which fleet manager? How do we prove that it is right? Then offer a small first step of four weeks with one question, one corner, and a comparison with a real week.
:::

::: can
- I can tell a model, a shadow and a twin apart.
- I can explain the bottleneck with the line of three stations.
- I can say what Mega simulates and what is real in it.
- I can name five things an asset needs besides good looks.
:::

::: quiz
Q: The computer shows live which machines are running, but nothing goes back. What is it?
A: A digital shadow.
Q: Why does a faster robot at station A not help?
A: Station B is the bottleneck. A only produces waiting parts more quickly.
Q: How do you prove that a twin deserves trust?
A: Validation: feed it with a real past week and compare its result with what really happened.
Q: A shelf in the scene is 2,700 metres long. What has happened?
A: The CAD file was in millimetres, and the scene reads metres.
:::
