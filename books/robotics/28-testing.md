# Testing, timing and finding faults
> Robots break in the real world. Good engineers break them first, on purpose, at home.

::: story The bridge of sticks
Tara builds a bridge of ice-cream sticks. She is proud and wants to put her glass elephant on it. "Wait," says grandfather, and puts a stone on it. Then two. At the third stone: *crack*.

Tara is sad. "No," he says, "this is wonderful! Now we know that it carries two stones and breaks **here**. The elephant weighs one stone. Now you may."
:::

## The pyramid of tests

```layers
Real robot | few, slow, expensive, true
Robot in simulation | hundreds each night
Several parts together | does the planner understand the detector?
Unit tests | thousands, each some milliseconds
```

Many small ones below, few big ones on top. A fault that a unit test finds costs a minute. The same fault in the hall costs a day, and on the customer's site a contract.

## Testing things that contain numbers

For geometry you often do not know the exact answer, but you know **rules that must always hold**. Such *property tests* are gold in robotics:

```python
import numpy as np
rng = np.random.default_rng(0)
def rotation(axis, a):
    x, y, z = axis / np.linalg.norm(axis)
    K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K

def test_rotation_properties():
    for _ in range(1000):
        R = rotation(rng.normal(size=3), rng.uniform(-7, 7))
        v = rng.normal(size=3)
        assert np.allclose(R @ R.T, np.eye(3))                             # columns stay at right angles
        assert np.isclose(np.linalg.det(R), 1)                             # no mirror
        assert np.isclose(np.linalg.norm(R @ v), np.linalg.norm(v))        # lengths stay
test_rotation_properties()
print("1000 random rotations keep all three rules")
```
```out
1000 random rotations keep all three rules
```

More such rules: `FK(IK(x)) = x`. There and back is nothing. A longer way costs never less. If I mirror the world, the plan is mirrored. Simulated energy does not grow by itself.

## Is it on time?

Average speed is not enough. A controller that needs 2 ms on average and **once a minute** 80 ms is a dangerous controller. Look at the **worst** cases:

```python
rng = np.random.default_rng(1)
ms = rng.gamma(4, .5, 20_000); ms[rng.choice(20_000, 12, replace=False)] += 60      # 12 hiccups
print(f"average {ms.mean():.1f} ms, middle {np.median(ms):.1f} ms")
print(f"99%: {np.percentile(ms, 99):.1f} ms   99.9%: {np.percentile(ms, 99.9):.1f} ms   worst: {ms.max():.1f} ms")
print(f"later than 20 ms: {np.sum(ms > 20)} times in {20_000 * .02 / 60:.1f} minutes at 50 Hz")
```
```out
average 2.0 ms, middle 1.8 ms
99%: 5.1 ms   99.9%: 7.4 ms   worst: 65.6 ms
later than 20 ms: 12 times in 6.7 minutes at 50 Hz
```

**Real-time** does not mean *quick*. It means **always before the deadline**. Hard real-time: late once is a failure (motor loop, brakes). Soft real-time: late is ugly (video).

What makes programs late? Printing and writing files in the loop, waiting for a network, asking for new memory, garbage collection in Python, other programs on the same core, a hot chip that slows down. Cures: do slow work in another thread, take all memory at the start, give the loop its own core and a high priority, and use a real-time Linux kernel.

## The watchdog

A small independent guardian: *"If I hear nothing from you for 100 ms, I bring the robot to a safe stop."* The controller must pet the dog in each round. If the program hangs, nobody pets, and the dog bites. Each robot needs one, and it must be simpler than what it guards.

```python
class Watchdog:
    def __init__(self, limit): self.limit, self.last = limit, 0.0
    def pet(self, now): self.last = now
    def bites(self, now): return now - self.last > self.limit
dog = Watchdog(0.100)
for t in (0.00, 0.02, 0.04, 0.06):  dog.pet(t)                # the program hangs after 0.06 s
for t in (0.10, 0.15, 0.17): print(f"{t:.2f} s:", "SAFE STOP" if dog.bites(t) else "fine")
```
```out
0.10 s: fine
0.15 s: fine
0.17 s: SAFE STOP
```

## How to find a fault: the detective's list

```flow
Reproduce | make it happen again, on purpose
Look | plot it, watch the video, read the first error
Halve | which half of the system is healthy?
One guess | "if it is the camera delay, then the error must grow with speed"
Test the guess | change one thing
Fix, and add a test | so that it never comes back
```

The most powerful word is **halve**. Replace the camera by a fixed, known answer: is the failure gone? Then it is in the first half. Replace the learned policy by a recorded one. Each step throws away half of the suspects.

::: warn The bug that disappears
"I restarted it and now it works" is not a repair. It is a bug that has learned to hide. Usually it is **timing**: two programs race, and the order is a matter of luck. Record, add time stamps, make the machine busy on purpose, and it will come back.
:::

## Trouble on purpose

Before the real world tests your robot, do it yourself. Switch on one trouble after the other, and watch where it breaks:

| Trouble | Simple way to simulate it |
|---|---|
| delay | use the picture from 1, 2, 5 steps ago |
| noise | add random millimetres |
| lost messages | drop 1 in 20 |
| weak motors | cut the largest torque by 20% |
| slippery things | lower the friction |
| moved camera | shift it by 5 mm |
| somebody pushes | a random force |

Make a table *trouble × strength → success*. Do not ask only "does it work?" Ask "**how much** does it take until it breaks, and does it break **gently**?"

::: key Words that experts use
- **Latency:** the time from the question to the answer. **Jitter:** how much this time varies. For control, jitter is often worse.
- **Hardware in the loop:** the real robot computer runs with a *simulated* body. It believes that it drives; only the cables know the truth.
- **MTBF** (mean time between failures): 400 hours of work with 8 stops give an MTBF of 50 hours. Customers ask for this number, not for the success rate.
:::

::: nv
Testing robots is a profession of its own: test developers for robotics write Python, run simulations each night, automate everything (CI) and have a good nose for faults. **Isaac Lab-Arena** (chapter 49) is NVIDIA's open framework for testing robot policies on a large scale in simulation.
:::

::: job
**"How would you test a new robot skill before delivery?"** Unit tests with rules (FK/IK) → simulation each night with random scenes and troubles, same seeds for old and new versions → a fixed set of real scenes with written success criteria → long run of 8 hours → safety tests (stop button, lost camera, power loss) → watch it after delivery and feed failures back. Mention numbers: how many trials, and why.
:::

::: can
- I can explain the pyramid of tests.
- I can write a rule that must hold for all rotations.
- I can explain why the 99.9% time counts more than the average.
- I can find a fault by halving.
:::

::: quiz
Q: What does real-time mean?
A: The result always comes before the deadline. Not simply "fast".
Q: Give a property test for inverse kinematics.
A: Put the result into FK and check that the hand is at the goal; also check the joint limits.
Q: Why must the watchdog be simple?
A: It must still work when the complicated program fails.
Q: A fault appears only when the PC is busy. What kind is it probably?
A: A timing fault: a race or a missed deadline.
Q: After you have fixed a bug, what else do you do?
A: Add a test that would have caught it.
:::
