# Legs and humanoids: falling forward, politely
> Walking is a controlled fall. The robot must catch itself twice each second.

::: story Tara stands on one leg
"Stand on one leg," says grandfather, "and tell me what your foot does."

Tara wobbles. Her foot presses with the toes, then with the heel, left edge, right edge. All the time! "I thought I was standing still."

"Nobody stands still," says grandfather. "Standing is a thousand tiny corrections. And walking? You let yourself **fall**, and put a foot there just in time."
:::

## Balance: three points on the floor

- **CoM**, centre of mass: the middle of your weight, near your belly button. Drop a plumb line from it.
- **Support polygon**: the area around your feet that touch the floor, as if a rubber band went around them.
- **CoP / ZMP**: the point where the floor pushes back, on average. It can never leave the support polygon.

If you stand still, the plumb line must fall inside the polygon. On one leg the polygon is one small foot. That is all you have.

While walking, the plumb line may leave the polygon, because you are moving. Then *speed* counts too. A beautiful formula tells where to put the foot to come to a stop, the **capture point**:

```formula
capture point = x + ẋ · √(h / g)
```

*where I am + how fast I go × a time that belongs to my height h.*

```python
import numpy as np
for v in (0.3, 0.8, 1.5):
    print(f"pushed with {v} m/s, body at 0.9 m: step {100 * v * np.sqrt(0.9 / 9.81):.0f} cm to stop")
```
```out
pushed with 0.3 m/s, body at 0.9 m: step 9 cm to stop
pushed with 0.8 m/s, body at 0.9 m: step 24 cm to stop
pushed with 1.5 m/s, body at 0.9 m: step 45 cm to stop
```

Push a friend softly and watch the foot. It goes there. Nobody taught them the formula.

## The upside-down pendulum

Your body on a leg is like a broom on a hand: an **inverted pendulum**. It falls faster the further it leans. The simplest useful model of walking, the *linear inverted pendulum* (LIP), is one line: `ẍ = (g/h)·(x − foot)`.

```python
def walk(foot_error, steps=8, h=0.9, T=0.4, dt=0.001):
    x, v, foot = 0.0, 0.5, 0.0
    w = np.sqrt(9.81 / h); out = []
    for s in range(steps):
        for _ in range(int(T / dt)):
            v += w * w * (x - foot) * dt; x += v * dt
        # a step a bit behind the capture point keeps us walking
        foot = x + v / w * (1 - 0.18) + foot_error
        out.append(v)
        if abs(v) > 5: return s + 1, out
    return steps, out
for e in (0.0, 0.03, -0.06):
    n, sp = walk(e)
    print(f"foot error {100 * e:+.0f} cm: speed after each step", np.round(sp, 2), "" if n == 8 else "FALL")
```
```out
foot error +0 cm: speed after each step [1.   0.58 0.33 0.19 0.11 0.06 0.04 0.02]
foot error +3 cm: speed after each step [ 1.    0.41  0.06 -0.14 -0.25 -0.32 -0.36 -0.38]
foot error -6 cm: speed after each step [1.   0.92 0.88 0.85 0.84 0.83 0.82 0.82]
```

A foot a few centimetres too far in front brakes so hard that the body goes backwards; too far behind, and the body hardly slows down at all. **Foot placement is steering, brake and gas pedal at once.**

## Gaits

A **gait** is a rhythm of feet. Four legs have many: walk (one foot at a time), trot (diagonal pairs), gallop. Two legs have walk (always one foot on the floor) and run (moments in the air). A small timing table describes them all:

```python
def show(name, offsets, on, legs=("front left ", "front right", "back left  ", "back right ")):
    print(name)
    for leg, o in zip(legs, offsets):
        print("  ", leg, "".join("#" if ((k / 24 - o) % 1) < on else "." for k in range(24)))
show("trot", (0, .5, .5, 0), .5)
show("walk", (0, .5, .75, .25), .75)
```
```out
trot
   front left  ############............
   front right ............############
   back left   ............############
   back right  ############............
walk
   front left  ##################......
   front right ######......############
   back left   ############......######
   back right  ......##################
```

`#` means foot on the floor. In the trot, two diagonal feet always work together. In the walk, three feet stand at any time: slow and very safe.

## Two ways to make a robot walk

**The classic way, model-based**

```flow
Gait plan | which foot when?
Foot places | near the capture point, on good ground
MPC | which floor forces keep the body up and moving? friction cone inside
Whole-body control | torques for all joints at the same time
```

**The learned way, reinforcement learning**: thousands of simulated robots fall for some hours, and a small network learns: *joint angles, gyro, wish → target angles for all joints*, 50 times a second. Below it the PD controller of chapter 15. Today nearly all impressive walking and dancing videos come from this way. Chapter 31 shows how.

**Whole-body control** solves the everyday conflict: keep balance (most important), do not break joint limits, put the hand on the door handle, look nice (least important). It is a list of wishes with priorities.

## Why humanoids?

| For | Against |
|---|---|
| stairs, doors, tools: our world is built for this body | wheels are cheaper and never fall |
| huge amounts of video of humans to learn from | 25 to 50 motors, much can break |
| one machine for many tasks | battery for about 2 to 4 hours |
| | a falling 60 kg machine is dangerous |

Honest answer: for one fixed task, a special machine wins. The bet on humanoids is a bet on **many tasks with one body and one brain**.

::: nv
**Isaac Lab** contains ready examples for walking robots with four and two legs. NVIDIA's humanoid work: the **GR00T** models (chapter 47), *GEAR-SONIC* and other whole-body controllers in the open GR00T-WholeBodyControl project, a reference humanoid workflow with the Unitree G1 in Isaac ROS, and **Jetson Thor** (chapter 46) as the computer in the chest. **Newton** (chapter 42) was started together with Google DeepMind and Disney Research, whose little walking robots made many people smile.
:::

::: warn Safety of falling robots
A legged robot that loses power does not stop, it **falls**. An emergency stop that cuts all motors can be the most dangerous button. Engineers define a safe state: sit down softly, then switch off. Until a test is routine, the robot hangs on a rope.
:::

::: job
**"Why do policies output joint angles and not torques?"** Because the PD loop below runs much faster, adds natural damping, and makes learning easier: a wrong angle for 20 ms is harmless, a wrong torque is not. Then say the honest other side: torque policies can be more agile and are used too, but they need higher rates and a better motor model.
:::

::: can
- I can explain CoM, support polygon and CoP on my own feet.
- I can use the capture point.
- I can compare the classic and the learned way of walking.
- I can give two honest arguments for and against humanoids.
:::

::: quiz
Q: You stand still. Where must the plumb line from your centre of mass fall?
A: Inside the support polygon.
Q: A robot is pushed forward at 1 m/s, its centre of mass is 1 m high. How far must it step?
A: About √(1/9.81) = 0.32 m.
Q: What is the difference between a walk and a run?
A: In a walk at least one foot is always on the floor; in a run there are moments in the air.
Q: What does whole-body control do?
A: It finds the torques for all joints together, so that important goals, such as balance, come before less important ones.
Q: Why is cutting the power not always the safe action?
A: The robot collapses and can hurt people or itself. First bring it into a safe pose.
:::
