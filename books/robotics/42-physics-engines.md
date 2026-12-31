# Physics engines: PhysX, MuJoCo, Newton
> What happens between two pictures, when one box touches another.

::: story The referee of the marbles
Tara and her friends play marbles in the yard. Two marbles collide, and nobody saw exactly when. A referee must decide **where they are now**, and quickly, because the next marble is already rolling.

A physics engine is this referee. Hundreds of times per second it asks: Who touches whom? How hard? Where does everything go? It must be fast. And it must be *fair enough*.
:::

## One step of a physics engine

```flow
Forces | gravity, motors, wind
Find contacts | who touches whom, where, how deep
Solve | which contact forces keep all rules at once?
Move on | new speeds, then new places
~ 60 to 1,000 times per second
```

### Finding contacts in two rounds

1,000 things give 499,500 pairs. Testing each exactly would take too long. So:

- **Broad phase**: put a simple box around each thing. Boxes do not overlap? Finished.
- **Narrow phase**: only for the few remaining pairs calculate exactly: point, direction (normal), depth.

```python
import numpy as np
rng = np.random.default_rng(1)
n = 1000; centre = rng.uniform(0, 20, (n, 3)); r = .3
def all_pairs():
    d = centre[:, None] - centre[None]                            # each with each
    return int((np.triu((d**2).sum(-1) < (2*r)**2, 1)).sum()), n * (n - 1) // 2
def sweep():
    order = np.argsort(centre[:, 0]); x = centre[order]; tests = hits = 0
    for i in range(n):
        for j in range(i + 1, n):
            if x[j, 0] - x[i, 0] > 2*r: break                     # sorted by x: all others are even farther away
            tests += 1; hits += ((x[i] - x[j])**2).sum() < (2*r)**2
    return int(hits), tests
a, b = all_pairs(), sweep()
print(f"each with each: {a[0]} contacts, {a[1]:>7,} exact tests")
print(f"sort first    : {b[0]} contacts, {b[1]:>7,} exact tests ({a[1]/b[1]:.0f}x fewer)")
```
```out
each with each: 56 contacts, 499,500 exact tests
sort first    : 56 contacts,  29,415 exact tests (17x fewer)
```

This trick is called **sweep and prune**. It is also a lovely example of why sorting is worth it.

## The hard part: contact

A box lies on the table. Which force does the table give? Exactly as much as needed so that the box does not sink in. Never pulling, only pushing. With friction there is a second rule:

```formula
sideways force  ≤  μ · pressing force        (the friction cone)
```

All contacts must fulfil this **at the same time**, and each one influences the others. In a tower of ten boxes the lowest feels the weight of all. That is why an engine has a **solver** that goes round and round and improves the answer. More **iterations** = more exact and slower.

Let us build a tiny one: a stack of boxes, each pressing on the one below. We need the contact forces.

```python
def stack(n, iterations, weight=10.0):
    """contact forces in a tower: f[i] = force between box i-1 (or the floor) and box i"""
    f = np.zeros(n + 1)                                   # f[n] stays 0: nothing lies on the top box
    for _ in range(iterations):
        for i in range(n):                                # go round: one contact after the other
            f[i] = max(0.0, weight + f[i + 1])            # carry the box and what presses from above
    return f[0]
for its in (1, 2, 4, 8, 10):
    print(f"{its:>2} rounds: floor carries {stack(10, its):5.1f} N of 100 N")
```
```out
 1 rounds: floor carries  10.0 N of 100 N
 2 rounds: floor carries  20.0 N of 100 N
 4 rounds: floor carries  40.0 N of 100 N
 8 rounds: floor carries  80.0 N of 100 N
10 rounds: floor carries 100.0 N of 100 N
```

With few rounds the floor carries too little: the tower sinks in and shakes. **Now you know why tall stacks and heavy-on-light chains are difficult for simulators**, and which knob helps.

## Hard or soft contact?

| | Idea | Good | Difficult |
|---|---|---|---|
| **Hard** (rules, impulses) | things must not go into each other | large time steps, stacks | jumps, bad for gradients |
| **Soft** (spring in the contact) | they may go in a tiny bit, then a spring pushes | smooth, good for learning and gradients | settings: too soft = sponge, too hard = explosion |
| **Position based** (XPBD) | shift places directly until the rules hold | cloth, ropes, very stable | less exact forces |

MuJoCo is the best-known one with (slightly) soft contacts. PhysX uses hard rules with a fast iterative solver (TGS or PGS).

## Maximal or reduced coordinates

An arm with seven joints:

- **Maximal**: each link has 6 numbers, and joints are rules that hold the links together. They can come apart a bit ("the arm stretches").
- **Reduced** (articulation): only the 7 joint angles are stored. The arm *cannot* come apart. For robots nearly always better.

In PhysX this is called **articulation**, in USD you mark it with the *articulation root*. The method inside is Featherstone's algorithm (chapter 14).

## Who is who

| Engine | Strong side | Where |
|---|---|---|
| **MuJoCo** | exact joints, soft contacts, very common in research | open source, Google DeepMind |
| **MuJoCo Warp / MJX** | the same on GPU with thousands of worlds | open source |
| **PhysX 5** | large scenes, many objects, soft bodies, particles | standard in Isaac Sim, open source |
| **Newton** | GPU engine on Warp and USD, several solvers, gradients | open source, Linux Foundation; begun by Disney Research, Google DeepMind and NVIDIA |
| **Bullet, Drake, Gazebo's engines** | teaching, exact analysis, ROS world | open source |

## Newton, line by line

**Newton** is not *one* solver. It is a frame with several: MuJoCo (rigid robots), XPBD and VBD (cloth, cables), Implicit MPM (sand, snow) and others. You describe the world once and choose the solver.

```sh
pip install "newton[examples]"        # Python 3.11 or newer
```

```py
import warp as wp
import newton

builder = newton.ModelBuilder()                                          # 1. the plan
ball = builder.add_body(xform=wp.transform((0.0, 0.0, 1.0), wp.quat_identity()), mass=1.0)
builder.add_shape_sphere(ball, radius=0.25)
builder.add_ground_plane()
model = builder.finalize()                                               # 2. from plan to GPU arrays

solver = newton.solvers.SolverXPBD(model)                                # 3. the referee
state_0, state_1 = model.state(), model.state()                          # 4. now and next
control = model.control()                                                # motor commands (none here)
pipeline = newton.CollisionPipeline(model)
contacts = pipeline.contacts()

for step in range(120):                                                  # two seconds
    state_0.clear_forces()
    pipeline.collide(state_0, contacts)                                  # who touches whom?
    solver.step(state_0, state_1, control, contacts, 1.0 / 60.0)         # solve and move on
    state_0, state_1 = state_1, state_0                                  # swap: next becomes now
print(state_0.body_q.numpy()[0])                                         # place + quaternion
```

You recognise everything: plan, model, state, contacts, solver. **`Model`** never changes (masses, shapes). **`State`** changes in each step (places, speeds). This separation is the reason why thousands of worlds fit on one card.

In Isaac Lab you can even change the engine with one word on the command line (chapter 43). That is a free sim-to-sim test.

## How you check a simulator

Never believe a pretty film. Six small tests with a known answer:

1. **Free fall**: ½·g·t².
2. **Slope**: a box starts to slide exactly when tan(angle) > μ.
3. **Stack**: five boxes stand still for ten seconds.
4. **Pendulum**: energy stays nearly the same.
5. **Push**: speed after a push = impulse / mass.
6. **Half the step**: does the result change? Then the step was too large.

Test 2 with our own small simulation:

```python
def slides(angle, mu, g=9.81, dt=.001):
    v = 0.0
    for _ in range(1000):
        pull = g * np.sin(angle); most = mu * g * np.cos(angle)      # friction can give at most this
        if v == 0 and pull <= most: continue                          # static: friction holds
        v = max(0.0, v + (pull - most) * dt)
    return v
mu = .5
print(f"should start at {np.degrees(np.arctan(mu)):.1f} degrees")
for deg in (20, 26, 27, 35):
    v = slides(np.radians(deg), mu)
    print(f"{deg} degrees: {'slides, after 1 s ' + format(v, '.2f') + ' m/s' if v > 0 else 'stands still'}")
```
```out
should start at 26.6 degrees
20 degrees: stands still
26 degrees: stands still
27 degrees: slides, after 1 s 0.08 m/s
35 degrees: slides, after 1 s 1.61 m/s
```

::: warn "Physically accurate" is not a yes or no
Ask: accurate **for what**? For walking you need good contact on the feet. For insertion you need exact shapes and small steps. For a mobile robot in a corridor, a simple model is enough. A simulator is a tool, and each tool has its measure.
:::

::: job
**"The apple in your gripper slowly slips out of the gripper in simulation. What do you check?"** Friction on both materials and how they are combined, contact force (drive strength!), number of contact points (patch friction), solver iterations, time step, mass ratio finger to cube, collision shape of the fingertips. And the comparison: does it slip in reality too?

**"PhysX or Newton?"** Depends on the task: PhysX has the longest use in large scenes; Newton is open, runs on Warp, offers several solvers and gradients. The professional answer is to test the policy in both.
:::

::: can
- I can describe the four parts of a physics step.
- I can explain broad and narrow phase.
- I can explain solver iterations with the tower.
- I can explain Model and State in Newton.
- I know six tests for a simulator.
:::

::: quiz
Q: Why are there a broad and a narrow phase?
A: The broad phase quickly throws out pairs that cannot touch. Only the rest is calculated exactly.
Q: What does the friction cone say?
A: The sideways force can be at most friction number times pressing force.
Q: Your tower of boxes shakes. Which two knobs do you try first?
A: More solver iterations and a smaller time step.
Q: Why do robots use reduced coordinates?
A: Only joint angles are stored, so links cannot come apart, and there are fewer numbers.
Q: Why does Newton keep two states?
A: It reads from "now" and writes to "next", so threads do not disturb each other; then they are swapped.
:::
