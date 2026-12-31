# From simulation to the real world
> In the computer everything works. Then the robot touches a real floor.

::: story The swimming course on the sofa
Tara's cousin learned swimming from a video. On the sofa, his arms were perfect. Then he jumped into the pool, and the water was cold, wet and *pushed back*.

Nothing in the video was wrong. But it had left something out.
:::

## The gap

The **sim-to-real gap** is everything in which the simulation differs from the world.

| Area | In simulation | In reality |
|---|---|---|
| Motors | do at once what you say | friction, backlash, delay, heat, voltage |
| Contact | one friction number | dust, oil, rubber that ages |
| Sensors | exact, at once | noise, delay, lost messages, dirt on the lens |
| Pictures | clean light | reflections, shadows, backlight |
| Body | CAD weight | cables, screws, a battery that was moved |
| Timing | each step exactly 20 ms | sometimes 23, sometimes 60 |

## Three medicines

### 1. Make the simulation better: system identification

Move the real robot, record it, and turn the knobs of the simulation until it does the same.

```python
import numpy as np
from itertools import product
rng = np.random.default_rng(0)
def joint(mass, friction, delay, dt=0.01, n=300):
    """A joint that follows a sine wave with a spring-like controller"""
    q = w = 0.0; out, waiting = [], [0.0] * 20
    for k in range(n):
        waiting.append(np.sin(3 * k * dt))
        goal = waiting[-1 - delay]
        torque = 40 * (goal - q) - 4 * w - friction * np.tanh(w / .05)
        w += torque / mass * dt; q += w * dt; out.append(q)
    return np.array(out)
real = joint(1.3, 1.1, 3) + rng.normal(0, .003, 300)          # the "real robot": nobody told us these numbers
def miss(p): return np.sqrt(np.mean((joint(*p) - real)**2))
print(f"with the numbers of the data sheet: {1000 * miss((1.0, 0.0, 0)):.1f} mrad away from reality")
best = min(product(np.arange(.8, 1.7, .1), np.arange(0, 2.1, .1), range(6)), key=miss)
print(f"best fit: mass {best[0]:.1f}, friction {best[1]:.1f}, delay {best[2]} steps -> {1000 * miss(best):.1f} mrad")
```
```out
with the numbers of the data sheet: 155.6 mrad away from reality
best fit: mass 1.3, friction 1.1, delay 3 steps -> 3.1 mrad
```

Three seconds of recording told us the hidden weight, the friction and the delay. **This is often the most useful day of a whole project**, and it is skipped surprisingly often.

### 2. Make the robot hard to surprise: domain randomisation

If you cannot know the friction exactly, train with *all* of them. Each simulated robot lives in a slightly different world: heavier, slippery, with delay, with a crooked camera, under purple light. For the policy, reality is then only one more variation.

```python
def score(kp, kd, mass, friction, delay):
    q = w = 0.0; waiting = [0.0] * 20; cost = 0
    for k in range(200):
        waiting.append(1.0 - q)                                # the measured error arrives late
        torque = np.clip(kp * waiting[-1 - delay] - kd * w - friction * np.tanh(w / .05), -60, 60)
        w += torque / mass * .01; q += w * .01
        cost += abs(1 - q) * .01
        if abs(q) > 5: return 9.0
    return cost
grid = list(product((20, 50, 100, 200, 400, 800), (2, 5, 10, 20, 40)))
worlds = [(rng.uniform(.7, 2), rng.uniform(0, 3), rng.integers(0, 13)) for _ in range(40)]   # up to 0.12 s late
one = min(grid, key=lambda g: score(*g, 1.0, 0.0, 0))                               # tuned in the perfect world
many = min(grid, key=lambda g: np.mean([score(*g, *w) for w in worlds]))            # tuned in 40 worlds
test = [(rng.uniform(.7, 2), rng.uniform(0, 3), rng.integers(0, 13)) for _ in range(200)]
for name, g in (("tuned in one perfect world", one), ("tuned in 40 random worlds ", many)):
    s = np.array([score(*g, *w) for w in test])
    print(f"{name}: kp {g[0]:>3}, kd {g[1]:>2} | perfect world {score(*g, 1., 0., 0):.2f} | 200 new worlds: average {s.mean():.2f}, worst {s.max():.2f}")
```
```out
tuned in one perfect world: kp 200, kd 20 | perfect world 0.13 | 200 new worlds: average 0.49, worst 1.45
tuned in 40 random worlds : kp 200, kd 40 | perfect world 0.21 | 200 new worlds: average 0.25, worst 0.38
```

The second controller is a little worse in the perfect world and much better everywhere else. This trade is the whole idea.

What people randomise:

- **Body**: masses ±10–20%, centre of mass, friction, motor strength, gains.
- **Time**: delay of actions and sensors, uneven steps.
- **World**: pushes, uneven ground, object size and place.
- **Pictures**: light, colours, textures, camera place, lens, blur, noise.

Too little: brittle. Too much: a shy policy that walks as if always on ice. Begin narrow, and widen as it succeeds (a **curriculum**).

### 3. Learn a little more in reality

Fine-tune with real data, learn only a small **residual** (a correction on top of the simulated policy), or let the policy feel its surroundings: give it the last 20 to 50 steps, and it guesses by itself "slippery floor today". This is **online adaptation**.

## The staircase to the real robot

```flow
Sim | works in your own simulator, with randomisation
Sim to sim | same policy in a DIFFERENT physics engine
Replay | send recorded real sensor data through the network: are the actions sensible?
Hanging | robot in a harness, low torque
Slow | on the ground, half speed, hand on the red button
Real | full speed, with a log of everything
~ each failure goes back to the start as a new test
```

**Sim-to-sim** is cheap and finds policies that only learned the peculiarities of one physics engine.

::: warn The boring errors come first
Before you talk about "the sim-to-real gap", check: joint **order**, **signs**, **units** (degrees or radians), zero positions, quaternion order (wxyz or xyzw!), same normalisation, same control rate, same filter. Nine of ten "gaps" on the first day are one of these.
:::

## How do you know what is missing?

Play the **same action list** in simulation and on the robot, and lay the curves on top of each other, joint by joint. Different at once? Motor model or gains. Shifted? Delay. Different only in contact? Friction. Slowly drifting? Mass or centre of mass. The curve tells you which knob to turn.

::: key Words that experts use
- **Residual policy:** a small learned correction on top of a classic controller that already works. It learns quickly and can't ruin much.
- **Distillation:** a big or all-knowing *teacher* network shows a small *student* network what to do. The student is the one that runs on the robot.
:::

::: nv
**Isaac Lab** has *event* settings that randomise masses, friction, gains and pushes at reset or during the run. **Isaac Sim Replicator** does the same for pictures. Because Isaac Lab can run the same task with different physics (PhysX or Newton), sim-to-sim is only one option on the command line.
:::

::: job
**"How would you close the sim-to-real gap for a gripper?"** A good order: measure first (same commands, compare curves), model the drive (delay, torque limit, friction), fix the contact settings, randomise what remains unknown, sim-to-sim, slow real tests with a fixed list of trials, then a small residual or a few real demonstrations. Finish with the number you would report: success rate with its uncertainty (chapter 35).
:::

::: can
- I can list six differences between simulation and reality.
- I can explain system identification and domain randomisation, and when to use which.
- I can describe the staircase to the real robot.
- I check order, sign and units first.
:::

::: quiz
Q: What is system identification?
A: Finding the numbers of a model (mass, friction, delay …) by comparing it with recordings of the real system.
Q: Why does domain randomisation help although no simulated world is right?
A: The policy learns behaviour that works in all of them, and reality is close to one of them.
Q: What does too much randomisation cause?
A: Overcautious, slow or bad behaviour, or training that does not succeed.
Q: Why test a policy in a second physics engine?
A: To find out whether it uses peculiarities of the first engine, before real hardware is at risk.
Q: Real and simulated curves have the same shape but are shifted in time. What is it?
A: A delay that is missing in the simulation.
:::
