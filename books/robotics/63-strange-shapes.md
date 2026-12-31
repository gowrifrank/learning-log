# Snakes, trunks, spiders on wires: the strange shapes
> Robots without legs, without bones, with six legs that hold a table. When the usual shape does not fit.

::: story The key behind the cupboard
The key has fallen behind the cupboard. Tara's arm is too thick. Bolt is far too big. Grandmother takes the soft hose of the vacuum cleaner, pushes it round two corners, and *plop*, there is the key.

"No motors in the hose, no elbow, no brain," says grandfather. "And today it was the best robot in the house. **The shape does half of the thinking.**"
:::

## Parallel robots: many arms, one hand

Your arm is a **serial** robot: shoulder, elbow, wrist in a row. Every joint carries all the joints after it, and small errors add up.

In a **parallel** robot several legs hold *the same* plate. The motors stay on the ground.

| Robot | Shape | Known from |
|---|---|---|
| **Stewart platform** | a table on six legs that change their length | flight simulators, telescopes |
| **Delta robot** | three light arms hang from the ceiling | putting chocolates into boxes, several a second |
| **Cable robot** | a plate on eight wires | the camera that flies over a stadium |

| | Serial arm | Parallel robot |
|---|---|---|
| Reach | large | small |
| Stiff and exact | middle | very |
| Speed | middle | very high |
| Forward kinematics | easy | **hard** |
| Inverse kinematics | hard | **easy** |

The last two lines are upside down! Look how easy the inverse is for the six-legged table. Where does the leg end on the plate? Turn the plate, move it, subtract the foot. The leg's length is the length of this arrow:

```formula
leg = | place + turn · corner of the plate − foot on the ground |
```

```python
import numpy as np
deg = np.radians
foot  = np.array([[np.cos(a), np.sin(a), 0] for a in deg(np.array([10, 110, 130, 230, 250, 350]))]) * 1.0
plate = np.array([[np.cos(a), np.sin(a), 0] for a in deg(np.array([50, 70, 170, 190, 290, 310]))]) * 0.6
def turn(roll, pitch, yaw):
    (a, b, c), (d, e, f) = np.cos([roll, pitch, yaw]), np.sin([roll, pitch, yaw])
    return np.array([[1, 0, 0], [0, a, -d], [0, d, a]]) @ np.array([[b, 0, e], [0, 1, 0], [-e, 0, b]]) @ np.array([[c, -f, 0], [f, c, 0], [0, 0, 1]])
def legs(place, R): return np.linalg.norm(place + plate @ R.T - foot, axis=1)
up = np.array([0, 0, 1.0])
print("level:       ", legs(up, turn(0, 0, 0)).round(3))
print("10 cm up:    ", legs(up + [0, 0, .1], turn(0, 0, 0)).round(3))
print("tilted by 10°:", legs(up, turn(deg(10), 0, 0)).round(3))
```
```out
level:        [1.2 1.2 1.2 1.2 1.2 1.2]
10 cm up:     [1.285 1.285 1.285 1.285 1.285 1.285]
tilted by 10°: [1.266 1.286 1.216 1.186 1.123 1.133]
```

Three lines of mathematics, no search. The *forward* question ("the legs are this long, where is the plate?") has up to 40 answers and must be solved by trying and improving, as in chapter 12.

## Snakes: many joints, no feet

A snake robot is a chain of 10 to 20 equal joints. It goes through pipes and rubble, swims, and climbs a pole by winding round it.

How can it move forward by only wriggling? Its belly slides easily *along* the body and badly *across* it, as an ice skate does. Each joint does the same wave as its neighbour, only a little later:

```formula
joint i = size · sin( speed · time + i · shift ) + steering
```

```python
def crawl(shift, bend=0.0, n=10, size=.7, speed=2.0, seconds=20, dt=.005, along=1.0, across=12.0):
    """A chain of n short sticks on the floor. No motors on the ground, only bending."""
    th0, p = 0.0, np.zeros(2)                    # direction of the first stick, place of the first joint
    L = .1
    def shape(t): return np.concatenate([[0], np.cumsum(size * np.sin(speed * t + shift * np.arange(n - 1)) + bend)])
    def middle(th0, p, t):
        a = th0 + shape(t)
        d = np.stack([np.cos(a), np.sin(a)], 1) * L
        ends = p + np.vstack([[0, 0], np.cumsum(d, 0)])
        return (ends[1:] + ends[:-1]) / 2, d / L
    first = middle(th0, p, 0)[0].mean(0)
    for k in range(int(seconds / dt)):
        t = k * dt
        m0, d = middle(th0, p, t); m1, _ = middle(th0, p, t + dt)
        v = (m1 - m0) / dt                       # how the sticks would move if the first one stood still
        A, b = np.zeros((3, 3)), np.zeros(3)     # find the push and turn for which all friction forces add up to zero
        for m, di, vi in zip(m0, d, v):
            K = along * np.outer(di, di) + across * (np.eye(2) - np.outer(di, di))
            J = np.array([[1, 0, -(m - p)[1]], [0, 1, (m - p)[0]]])
            A += J.T @ K @ J; b -= J.T @ K @ vi
        s = np.linalg.solve(A, b)
        p = p + s[:2] * dt; th0 += s[2] * dt
    return np.linalg.norm(middle(th0, p, seconds)[0].mean(0) - first)
print(f"wave from head to tail: {crawl(.7):.2f} m in 20 s")
print(f"all joints together:    {crawl(0):.2f} m in 20 s")
print(f"wave, but the belly slides equally in all directions: {crawl(.7, across=1.0):.2f} m")
```
```out
wave from head to tail: 3.17 m in 20 s
all joints together:    0.22 m in 20 s
wave, but the belly slides equally in all directions: 0.03 m
```

Two lessons. Without the *shift* between neighbours almost nothing travels. And without the special belly even the best wave goes nowhere. **Movement is always a deal with the ground.**

## Soft robots: no bones at all

An elephant's trunk, an octopus arm, a rubber finger filled with air. Soft robots are kind to eggs and to people, and they fit themselves to a shape without calculating it.

How do you describe a robot without joints? A common trick is to pretend that each piece bends into a part of a circle (**constant curvature**):

```python
def tip(length, bend):                           # bend = total angle in radians
    if abs(bend) < 1e-9: return np.array([0.0, length])
    r = length / bend
    return np.array([r * (1 - np.cos(bend)), r * np.sin(bend)])
for a in (0, 45, 90, 180):
    x, z = tip(.30, deg(a))
    print(f"bent by {a:3d}°: tip {100 * x:5.1f} cm to the side, {100 * z:5.1f} cm up")
```
```out
bent by   0°: tip   0.0 cm to the side,  30.0 cm up
bent by  45°: tip  11.2 cm to the side,  27.0 cm up
bent by  90°: tip  19.1 cm to the side,  19.1 cm up
bent by 180°: tip  19.1 cm to the side,   0.0 cm up
```

| Good at | Bad at |
|---|---|
| gripping fruit, touching people | heavy loads, exact places |
| falling, being stepped on | being simulated quickly |
| cheap material | the rubber gets tired, air leaks |

## Climbers

| Way to hold on | Works on |
|---|---|
| Magnets | ships, steel bridges, tanks |
| Suction cups or a fan that sucks | glass, smooth walls |
| Claws and tiny hooks | brick, bark |
| Dry glue like a gecko's foot | glass, very clean walls |

A climber has one question before all others: *what happens when one foot lets go?* The answer must never be "it falls".

## Robots from pieces

**Modular robots** are many equal cubes or links that can join in a new way: a snake for the pipe, then a four-legged walker for the field. Beautiful idea, hard in practice: every connection must carry force, power *and* data, and it must open again after it was dirty.

**Micro-robots** are smaller than a millimetre. At that size water feels like honey, nothing glides, and a battery does not fit in. They are moved from outside, mostly with magnetic fields. Research works on carrying medicine to one place in the body.

::: try A gripper from the kitchen
Fill a balloon with ground coffee. Press it softly on a spoon and suck the air out with a straw. The coffee gets hard and holds the spoon. Blow in, and it lets go. This is a real robot gripper (it is called *granular jamming*), and it needs neither fingers nor a camera.
:::

::: nv
Rigid chains such as snakes are ordinary articulations in PhysX. Soft bodies and cloth need other solvers: finite elements, particles, or the vertex block solver in *Newton* (chapter 42). Closed loops, such as the legs of a Stewart platform, need an extra joint that closes the ring, because an articulation is a tree.
:::

::: job
**"Delta robot or six-axis arm for this packing line?"** Ask four things: how heavy (Delta: light), how far (Delta: small area below it), how fast (Delta wins), which turns are needed (a plain Delta keeps its plate level; only one extra turn). Chocolates: Delta. Car doors: arm. Say the reason: the Delta's motors do not move, so the moving part is very light.
:::

::: can
- I can explain why a parallel robot is stiff, quick and has a small reach.
- I can write the leg length of a Stewart platform.
- I can explain why a snake needs a wave *and* a belly that slides better along than across.
- I can name two jobs for which a soft robot is the better choice.
:::

::: quiz
Q: For which kind of robot is the inverse kinematics the easy direction?
A: For parallel robots. Each leg can be calculated alone.
Q: All joints of a snake robot bend at the same time in the same way. What happens?
A: It opens and closes like a bow and stays more or less at its place. The wave needs a shift from joint to joint.
Q: Why can't a Stewart platform be described as a simple tree of joints?
A: Its legs form closed rings: ground, leg, plate, other leg, ground.
Q: A soft arm of 30 cm is bent to a half circle. How far is the tip from the base?
A: The half circle has a length of 30 cm, so its diameter is 30 / 1.57 = 19.1 cm.
:::
