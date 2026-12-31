# Dynamics: weight, swing and push
> Kinematics says where. Dynamics says how hard you must push to get there.

::: story The heavy door
Tara pushes the big door of the temple. At first nothing. Then slowly it moves. Now it is moving, and grandfather calls: "Stop it before it hits the wall!" She has to pull hard. The door **wants** to go on.

Heavy things do not like to start, and they do not like to stop. This is **inertia**. If you know it, you can push at the right moment with the right strength. If you do not, you break the wall.
:::

## Newton in one line

```formula
F = m · a        τ = I · α
```

Push = mass × acceleration. For turning: torque = **inertia** × angular acceleration. Inertia is "mass that sits far from the axis": it grows with the **square** of the distance. A skater who pulls in her arms spins faster, because the inertia shrinks.

```python
import numpy as np
m = 0.5
for r in (0.2, 0.4, 0.8):
    print(f"0.5 kg at {r} m: inertia {m * r * r:.3f} kg·m²")
```
```out
0.5 kg at 0.2 m: inertia 0.020 kg·m²
0.5 kg at 0.4 m: inertia 0.080 kg·m²
0.5 kg at 0.8 m: inertia 0.320 kg·m²
```

Twice the distance, four times the inertia. So: **keep the hand light.** Each gram in the gripper costs more than a gram in the base.

## The big equation of robots

All arms and legs in the world obey this:

```formula
M(q)·q̈ + C(q, q̇)·q̇ + g(q) = τ + Jᵀ·F
```

Do not be afraid. It is a sentence:

| Piece | In words | You feel it when |
|---|---|---|
| M(q)·q̈ | the pushing needed to speed up | you start or stop a heavy door |
| C(q, q̇)·q̇ | forces from swinging | you swing your upper arm and your forearm flies out |
| g(q) | holding against gravity | you hold a bucket |
| τ | what the motors give | — |
| Jᵀ·F | what the world pushes at the hand | you lean on a table |

There are also friction and the inertia of the motors, which real robots cannot ignore.

Two questions use the same equation:

- **Inverse dynamics**: I want this movement; which torques do I need? → used in *control*.
- **Forward dynamics**: I give these torques; what will happen? → used in *simulation*.

::: key
A physics simulator is forward dynamics + chapter 9: calculate q̈ from the torques, then speed += q̈·dt, position += speed·dt. That is all Isaac Sim, MuJoCo and Newton do at their core. (Contact is the hard part; see chapter 42.)
:::

## A pendulum, the smallest robot

One stick, one joint. Inertia `m·l²`, gravity torque `m·g·l·sin θ` (θ from the hanging position).

```python
m, l, g = 1.0, 0.5, 9.81
I = m * l * l
def simulate(torque, seconds, theta=0.0, dt=0.002, friction=0.05):
    w = 0.0
    for i in range(int(seconds / dt)):
        a = (torque(theta, w) - m * g * l * np.sin(theta) - friction * w) / I     # forward dynamics
        w += a * dt
        theta += w * dt
    return np.degrees(theta), w

hold_30 = m * g * l * np.sin(np.radians(30))
print(f"to hold 30 degrees we need {hold_30:.2f} N·m")
print("nothing, start at 30 degrees, after 20 s: %.1f degrees" % simulate(lambda t, w: 0, 20, np.radians(30))[0])
print("constant %.2f N·m from the bottom, after 20 s: %.1f degrees" % (hold_30, simulate(lambda t, w: hold_30, 20)[0]))
comp = lambda t, w: m * g * l * np.sin(t)
print("gravity compensation, start at 70 degrees, after 5 s: %.1f degrees" % simulate(comp, 5, np.radians(70))[0])
```
```out
to hold 30 degrees we need 2.45 N·m
nothing, start at 30 degrees, after 20 s: 3.9 degrees
constant 2.45 N·m from the bottom, after 20 s: 25.8 degrees
gravity compensation, start at 70 degrees, after 5 s: 70.0 degrees
```

Look at the last line. **Gravity compensation**: give at each moment exactly the torque that carries the weight. The arm floats like an astronaut; you can push it with one finger and it stays where you leave it. Many research robots have this mode for teaching by hand.

## Two sticks: they disturb each other

```python
def two_link(q, dq, m1=1.0, m2=0.8, l1=.30, l2=.25):
    c2, s2 = np.cos(q[1]), np.sin(q[1])
    a, b, d = m1*l1**2 + m2*(l1**2 + l2**2), m2*l1*l2, m2*l2**2       # point masses at the ends
    M = np.array([[a + 2*b*c2, d + b*c2], [d + b*c2, d]])
    C = np.array([-b*s2*(2*dq[0]*dq[1] + dq[1]**2), b*s2*dq[0]**2])
    return M, C

for elbow in (0, 90, 180):
    M, _ = two_link(np.radians([0, elbow]), np.zeros(2))
    print(f"elbow {elbow:>3} deg: the shoulder feels inertia {M[0,0]:.3f}, coupling {M[0,1]:+.3f}")
M, C = two_link(np.radians([0, 90]), np.array([3.0, 0.0]))
print("shoulder turns at 3 rad/s; torque needed just to keep the elbow still:", np.round(C[1], 2), "N·m")
```
```out
elbow   0 deg: the shoulder feels inertia 0.332, coupling +0.110
elbow  90 deg: the shoulder feels inertia 0.212, coupling +0.050
elbow 180 deg: the shoulder feels inertia 0.092, coupling -0.010
shoulder turns at 3 rad/s; torque needed just to keep the elbow still: 0.54 N·m
```

For the shoulder, a stretched arm feels more than three times as heavy as a folded one. And a turning shoulder pulls at the elbow, though nobody touched the elbow. A good controller knows this *before* it happens (chapter 16).

## Where do the numbers come from?

Mass and inertia of each link come from the CAD drawing or a data sheet, but cables, screws and grease are not in the drawing. So we measure: move the robot in many ways, record torques and movement, and search for the numbers that explain the recording. This is **system identification**. In chapter 34 it is the first medicine against the gap between simulation and reality.

::: warn The inertia trap in simulators
A link with zero mass, or an inertia that is a thousand times too small, lets the simulation **explode**: the robot flies away. If your imported robot dances on its own, look at masses and inertias first. As a rule, inertia is about mass × size² ÷ 6 to 12 for a box. If your number is far from that, it is wrong.
:::

```python
def box_inertia(mass, a, b, c):
    return mass / 12 * np.array([b*b + c*c, a*a + c*c, a*a + b*b])
print("1.2 kg link of 5 x 5 x 30 cm:", np.round(box_inertia(1.2, .05, .05, .30), 5))
```
```out
1.2 kg link of 5 x 5 x 30 cm: [0.00925 0.00925 0.0005 ]
```

::: nv
In USD the mass, the centre of mass and the inertia sit on each rigid body, and a joint can have friction and *armature* (the reflected inertia of the motor behind its gears, chapter 3). Forgetting the armature is a very common reason for a policy that works in simulation and shakes on the real robot.
:::

::: job
**"Explain the manipulator equation."** Do not recite letters. Say: inertia times acceleration, plus swinging forces, plus gravity, equals motor torque plus contact force. Then give one use for each direction: inverse dynamics for control, forward dynamics for simulation. Extra point: M depends on the pose, is symmetric and always positive.
:::

::: can
- I can explain inertia with a door and a skater.
- I can tell the big equation as one spoken sentence.
- I can say what forward and inverse dynamics are for.
- I can explain gravity compensation.
:::

::: quiz
Q: A mass moves from 0.2 m to 0.6 m from the axis. How does its inertia change?
A: Nine times larger, because of the square.
Q: Which direction of dynamics does a simulator use?
A: Forward dynamics: from torques to acceleration.
Q: The arm floats and stays where you leave it. Which controller runs?
A: Gravity compensation.
Q: Your imported robot explodes at the first step. Three suspects?
A: Wrong masses or inertias, links that start inside each other (collision), a time step that is too large or joint gains that are too high.
Q: Why does the forearm fly out when you swing your upper arm?
A: Because of the swinging (centrifugal and Coriolis) forces, the C term.
:::
