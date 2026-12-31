# Robots that help bodies: surgery, exoskeletons, new hands and legs
> When the robot touches a person, the most important word is "gently".

::: story Grandmother's hand
Grandmother's hand shakes a little when she threads a needle. Tara has an idea. She clamps two rulers together so that a big movement at one end makes a tiny movement at the other.

Grandmother moves her hand by two centimetres. The needle moves by two millimetres. And the shaking? It is ten times smaller as well.

"You have built an operating robot," says grandfather. He is only half joking.
:::

## The surgeon does not disappear

In most operating robots of today the robot decides **nothing**. The surgeon sits at a console, looks at a 3D picture and moves two handles. The robot copies the movement inside the body with thin instruments. It is teleoperation (chapter 32) at its finest.

What does the robot add?

| Help | How |
|---|---|
| **Scaling** | 5 cm of the hand become 1 cm of the tip |
| **No tremor** | a filter removes the shaking |
| **More joints** | a tiny wrist *inside* the body, behind a cut of 8 mm |
| **Better eyes** | large, bright, in 3D |
| **A chair** | an operation can take six hours |

Here is the needle of grandmother in numbers. The hand wants to draw a slow line, but it trembles with about 9 swings per second (typical is 8 to 12):

```python
import numpy as np
rng = np.random.default_rng(0)
dt = .002; t = np.arange(0, 6, dt)
wish = 20 * np.sin(2 * np.pi * .25 * t)                          # the hand's slow wish, in mm
hand = wish + .8 * np.sin(2 * np.pi * 9 * t + rng.normal(0, .02, t.size).cumsum())
def smooth(x, cut):                                               # two simple low-pass filters in a row
    k = 1 - np.exp(-2 * np.pi * cut * dt)
    for _ in range(2):
        y, out = x[0], np.empty_like(x)
        for i, v in enumerate(x): y += k * (v - y); out[i] = y
        x = out
    return x
S = np.stack([np.sin(2 * np.pi * .25 * t), np.cos(2 * np.pi * .25 * t), np.ones_like(t)], 1)[1000:]
def shake(x): return np.std(x[1000:] - S @ np.linalg.lstsq(S, x[1000:], rcond=None)[0]) * np.sqrt(2)   # what is left without the slow line
def late(x): return min(range(0, 200), key=lambda k: np.sum((x[1000 + k:] - wish[1000:t.size - k])**2)) * dt * 1000
print(f"bare hand:           shake {shake(hand):.3f} mm")
print(f"scaled 5 : 1:        shake {shake(hand) / 5:.3f} mm")
for cut in (6, 3, 1.5):
    f = smooth(hand, cut)
    print(f"scaled + filter {cut:3} Hz: shake {shake(f) / 5:.3f} mm, but {late(f):3.0f} ms late")
```
```out
bare hand:           shake 0.798 mm
scaled 5 : 1:        shake 0.160 mm
scaled + filter   6 Hz: shake 0.050 mm, but  52 ms late
scaled + filter   3 Hz: shake 0.016 mm, but 104 ms late
scaled + filter 1.5 Hz: shake 0.005 mm, but 208 ms late
```

There it is again, the old bargain of every filter: **the smoother, the later**. A surgeon notices about a tenth of a second. So one filters softly and lets the scaling do the rest. (Better filters know that tremor is a swing at one certain speed and remove only that.)

## The point that must not move

The instrument goes through a small hole in the belly. The hole must not be pulled. So the instrument may turn *around* the hole and slide in and out, but never move sideways there. The point is called the **remote centre of motion**.

It has a funny effect: outside left means inside right, as with an oar in a boat. The computer turns it back, so that the surgeon does not feel it.

Some robots guarantee this point by their *mechanics*: the rods simply cannot do anything else. This is the safest kind of software: none.

## Robots you wear

An **exoskeleton** is a robot around your body. Two kinds:

- **For people who cannot walk:** the robot does the steps. It must balance or be used with crutches.
- **For people who work hard:** it helps the back or the shoulders with a part of the force.

The question is always: *how does it know what I want?* Buttons are slow. Better: feel the first tiny movement, or listen to the muscles. Muscles make small electric signals before they pull; sticky pads on the skin can hear them (**EMG**).

The second question: *how do I not fight against the person?* The answer is **impedance control** from chapter 16: behave like a soft spring, not like a rail.

```python
def leg_meets_robot(k, d, seconds=1.0, dt=.001):
    """The robot leads the knee along its plan. After 0.3 s the person suddenly stops the leg. How hard is the push?"""
    worst = 0
    for i in range(int(seconds / dt)):
        s = i * dt
        plan = 60 * np.sin(np.pi * s) ; speed = 60 * np.pi * np.cos(np.pi * s)
        person = plan if s < .3 else 60 * np.sin(np.pi * .3)      # the knee stays where it is
        v = speed if s < .3 else 0
        worst = max(worst, abs(np.radians(k * (plan - person) + d * (speed - v))))
    return worst
for name, k, d in (("like a rail", 800, 20), ("firm", 120, 5), ("gentle", 30, 2)):
    print(f"{name:12s} largest turning push on the knee: {leg_meets_robot(k, d):6.1f} Nm")
print("for comparison: a strong adult's knee can push with roughly 150 to 200 Nm")
```
```out
like a rail  largest turning push on the knee:  740.9 Nm
firm         largest turning push on the knee:  117.7 Nm
gentle       largest turning push on the knee:   31.9 Nm
for comparison: a strong adult's knee can push with roughly 150 to 200 Nm
```

The rail wins against the person. That must never happen. The gentle one gives way, and the person stays the boss of the own knee.

## New hands, new legs

| | What it does | What is hard |
|---|---|---|
| **Smart knee** | feels each step, brakes the knee in time | stairs, stumbling |
| **Powered ankle** | pushes at the end of the step as a calf does | weight, battery |
| **Bionic hand** | several grips, chosen by muscle signals | feeling what the hand touches |

The best hand is worth nothing if it stays in the drawer. People stop using a prosthesis because it is heavy, slow, loud or hot, not because the algorithm is bad. **Weigh it before you train it.**

A good modern idea is **shared control**: the person says *what* ("take the cup"), the hand's little camera and its reflexes do the *how* (chapter 64).

## The rules are different here

A robot for medicine needs permission from the state. That takes years and a mountain of paper: what can go wrong, how likely, what have you done against it, and the proof. Software for medicine has its own norms, for example *IEC 62304* (how it is written) and *ISO 14971* (how risks are judged). Learn the words; experts are needed for the rest.

::: warn Do not experiment on people
Never connect a motor to a person's joint in a hobby project, not even to your own. A small gearbox can break a finger, and a wrong sign in the program is enough. Build it for a wooden doll.
:::

::: try Your own tremor filter
Tie a pencil to the end of a 60 cm stick and hold the stick near its far end. Draw a circle. Now hold the stick loosely with a second person's hand at the middle as a hinge. Big movements outside, small ones inside, and left becomes right. You have felt scaling and the remote centre of motion.
:::

::: nv
NVIDIA has its own healthcare branch of this world: *Isaac for Healthcare*, a collection of workflows with simulated operating rooms, ultrasound and instruments, built on Isaac Sim and Isaac Lab, and *Holoscan* for processing sensor and video streams with little delay. Look at [developer.nvidia.com/isaac/healthcare](https://developer.nvidia.com/isaac/healthcare) for its present state.
:::

::: job
**"How do you make a robot safe that touches a patient?"** Go from the outside to the inside. Mechanics first: small motors, soft parts, end stops, a centre of motion by design. Then electronics: independent force limits, a stop button, brakes without power. Then software: limits on speed and force, watchdog, impedance control. Then the process: risk analysis, tests, records. A clever policy is the *last* layer, never the only one.
:::

::: can
- I can explain scaling and tremor filtering and why a filter makes things late.
- I can explain the remote centre of motion with an oar.
- I can explain why an exoskeleton must feel like a spring and not like a rail.
- I can say why the weight of a prosthesis matters more than its algorithm.
:::

::: quiz
Q: Who makes the decisions in most operating robots of today?
A: The surgeon. The robot copies the movements, scales them and removes the shaking.
Q: Tremor is filtered with a cut at 1.5 Hz. What is the disadvantage?
A: The instrument follows clearly later than the hand, and the surgeon feels it.
Q: Why does the instrument's tip move to the right when the outer end goes to the left?
A: It turns around the hole in the skin, like an oar around its holder.
Q: What does shared control mean?
A: The person decides what should happen; the robot takes care of the small steps.
:::
