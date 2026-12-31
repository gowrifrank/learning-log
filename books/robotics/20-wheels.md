# Wheels: robots that drive
> Most working robots in the world have no arms at all. They roll.

::: story The parking lesson
Grandfather lets Tara steer a toy car. "Move it one hand to the right!" She turns the wheel to the right... the car goes forward **and** right. It will not slide sideways. She must go forward, back, forward, back.

A shopping trolley with four turning wheels can go sideways at once. "So wheels are not only for rolling," says Tara. "They decide what you **cannot** do."
:::

## Kinds of bases

| Base | Can go sideways? | Where |
|---|---|---|
| **Differential drive**: two driven wheels and a support wheel | no | vacuum cleaners, warehouse robots |
| **Car (Ackermann)**: front wheels steer | no, and needs a turning circle | cars, tractors |
| **Mecanum / omni**: rollers on the wheels | yes | factories with a clean floor |
| **Swerve**: each wheel steers | yes | heavy robots |
| **Tracks** | no | mud, stairs |

Robots that cannot go sideways are called **non-holonomic**. A frightening word for "you must park like a car".

## Differential drive in four lines

Left wheel and right wheel have speeds vL and vR, the wheels are W apart:

```formula
v = (vR + vL) / 2         ω = (vR − vL) / W
```

*The middle speed drives, the difference turns.* The pose of the robot on the floor is (x, y, θ).

```python
import numpy as np
def drive(pose, vl, vr, W, dt):
    v, w = (vr + vl) / 2, (vr - vl) / W
    x, y, th = pose
    return np.array([x + v * np.cos(th) * dt, y + v * np.sin(th) * dt, th + w * dt])

for name, vl, vr in (("same speed", .5, .5), ("right faster", .4, .6), ("opposite", -.2, .2)):
    p = np.zeros(3)
    for _ in range(200): p = drive(p, vl, vr, 0.4, 0.01)
    print(f"{name:13s} after 2 s: x {p[0]:.2f}  y {p[1]:.2f}  turned {np.degrees(p[2]):.0f} degrees")
```
```out
same speed    after 2 s: x 1.00  y 0.00  turned 0 degrees
right faster  after 2 s: x 0.84  y 0.46  turned 57 degrees
opposite      after 2 s: x 0.00  y 0.00  turned 115 degrees
```

The other way round, which a program sends all day: *I want v and ω, what do the wheels do?* `vL = v − ω·W/2`, `vR = v + ω·W/2`.

## Odometry: counting your steps with closed eyes

Wheel encoders count turns; from that the robot adds up where it is. This is **odometry**. It is smooth and quick, and **it always drifts**: a wheel slips, the tyre has less air, the error stays forever.

```python
rng = np.random.default_rng(0)
errors = []
for robot in range(200):
    true = guess = np.zeros(3)
    for _ in range(2000):                                         # 20 seconds, 10 metres
        true = drive(true, .5 * rng.normal(1.003, .05), .5 * rng.normal(1, .05), .4, .01)
        guess = drive(guess, .5, .5, .4, .01)
    errors.append(np.linalg.norm(true[:2] - guess[:2]))
print(f"after 10 m with closed eyes: typical error {np.median(errors):.2f} m, worst {max(errors):.2f} m")
```
```out
after 10 m with closed eyes: typical error 0.39 m, worst 0.97 m
```

One wheel is only 0.3% larger than believed. That is a third of a millimetre on a 10 cm wheel. And the robot is far off after ten metres, because a **small turn error becomes a large side error**. So a robot needs to look at the world from time to time (chapters 24 and 25).

## Following a path: pure pursuit

How does the robot follow a line on the map? Like a donkey behind a carrot: look at a point on the path some way ahead, and drive in a circle towards it.

```formula
curvature = 2 · sideways distance to the carrot / (distance to the carrot)²
```

```python
path = np.array([[s, 0.6 * np.sin(s)] for s in np.linspace(0, 8, 400)])
def pursue(ahead):
    p, v, worst = np.array([0, 0.3, 0.0]), 0.6, 0.0
    for step in range(1500):
        near = np.argmin(np.linalg.norm(path - p[:2], axis=1))
        if near >= len(path) - 12: break
        if step > 300: worst = max(worst, np.linalg.norm(path[near] - p[:2]))
        k = near
        while k < len(path) - 1 and np.linalg.norm(path[k] - p[:2]) < ahead: k += 1
        dx, dy = path[k] - p[:2]
        side = -np.sin(p[2]) * dx + np.cos(p[2]) * dy              # the carrot, seen from the robot
        w = v * 2 * side / (dx*dx + dy*dy)
        p = drive(p, v - w * .2, v + w * .2, .4, .01)
    return worst
for a in (0.2, 0.5, 1.2): print(f"carrot {a} m ahead: largest distance from the path {100 * pursue(a):.1f} cm")
```
```out
carrot 0.2 m ahead: largest distance from the path 1.2 cm
carrot 0.5 m ahead: largest distance from the path 1.6 cm
carrot 1.2 m ahead: largest distance from the path 13.8 cm
```

Carrot near: exact, but nervous at high speed. Carrot far: calm, but cuts the corners. So good robots move the carrot further away when they go faster.

## The two planners of a mobile robot

```layers
Global planner | "through the corridor, left, second door" (A* on the map, once per second)
Local planner | "there is a child, go around" (looks 3 m ahead, 10 to 20 times per second)
Wheel controller | v and ω become wheel speeds (100 times per second and more)
```

The map for this is a **costmap**: each cell has a price. A wall is forbidden, near the wall is expensive, the middle of the corridor is cheap. Then "shortest way" automatically becomes "safe way". In ROS 2 this whole system is called **Nav2**.

::: nv
**Isaac ROS** gives mobile robots GPU eyes: *cuVSLAM* (where am I, from camera pictures), *nvblox* (a 3D map from depth, which becomes a costmap for Nav2). **MobilityGen** in Isaac Sim records training data of driving robots. And **Mega** (chapter 50) tests whole fleets in a digital twin of a warehouse before the first real robot moves.
:::

::: job
**"The robot turns well on the test floor and badly on carpet."** The wheels slip: the wheel model is wrong there. Compare gyro and wheel odometry; use the gyro for turning, fuse both (chapter 24); measure the effective wheel distance W on each floor; lower the acceleration. Interviewers love when you suggest a *measurement* before a cure.
:::

::: try The square test, 10 minutes
Walk 5 steps, turn 90° right, four times, with **closed eyes** (with a friend to watch). How far from the start do you end? This famous test, driven in both directions, is how engineers calibrate a robot's wheels.
:::

::: can
- I can calculate v and ω from two wheel speeds.
- I can explain why odometry drifts.
- I can explain pure pursuit with a donkey.
- I can say what global and local planners do.
:::

::: quiz
Q: vL = 0.3, vR = 0.5, W = 0.4. v and ω?
A: v = 0.4 m/s, ω = 0.5 rad/s, a left turn.
Q: What does non-holonomic mean in plain words?
A: The robot cannot move directly in each direction, for example not sideways.
Q: Which small error hurts odometry most, distance or angle?
A: The angle. It turns into a sideways error that grows with each metre.
Q: What does a costmap add to a simple map of walls?
A: Prices. Places near walls or people are allowed, but expensive.
Q: Why two planners?
A: The far way changes rarely and takes longer to calculate; the near world changes each moment and needs quick answers.
:::
