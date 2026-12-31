# Safety: the robot must never surprise you badly
> The smartest part of a robot may fail. The safe part may not. So keep them apart.

::: story The scissors
"You may use the big scissors," says grandmother, "when you can tell me three things. How do you carry them? Where are they when you don't need them? What do you do when the doorbell rings?"

"Point down. In the drawer. Put them down first, *then* go."

"You see," says grandmother, "I did not ask whether you can cut."
:::

## Three words

| Word | Question |
|---|---|
| **Safety** | Can the machine hurt somebody by accident? |
| **Security** | Can somebody make it do harm on purpose? |
| **Reliability** | Does it do its job? |

A robot that stands still for ever is perfectly safe and perfectly unreliable. A robot with a stolen password is reliable and dangerous. You need all three.

## First think, then build: the risk table

Before anybody screws anything together, one goes through every situation: *What can happen? How bad? How often is somebody there? Can one jump aside?* Then one asks how much each protection must be trusted. This is a **risk assessment**, and it is the most important document of any robot cell.

And there is a fixed order for solutions:

1. **Remove the danger.** (No sharp edge. Less force. Slower.)
2. **Protect technically.** (Fence, light curtain, scanner, safe stop.)
3. **Warn and teach.** (Signs, training.) *Only for what is left.*

Beginners start with number 3, because a sign is cheap. A sign does not stop an arm.

## Four ways to work beside people

| Way | In simple words |
|---|---|
| **Stop when somebody enters** | the robot stands still, but stays switched on |
| **Hand guiding** | it moves only while you lead it and hold a button |
| **Speed and separation** | the nearer you come, the slower it gets; it stops before you can touch it |
| **Power and force limiting** | touching is allowed, but it must be softer than a limit |

The third one can be calculated. How far away must the scanner see you?

```formula
distance = your way + robot's way until it notices + robot's braking way + reserve
```

```python
def distance(robot_speed, notice=.10, stopping=.30, braking_way=None, reserve=.20, walking=1.6):
    """metres and seconds. walking 1.6 m/s is the usual assumption in the standards for a person who walks in."""
    if braking_way is None: braking_way = robot_speed * stopping / 2
    person = walking * (notice + stopping)
    return person + robot_speed * notice + braking_way + reserve
print("robot speed    needed distance    with an AI camera that needs 0.5 s to notice")
for v in (2.0, 1.0, .5, .25):
    print(f"{v:6.2f} m/s   {distance(v):10.2f} m   {distance(v, notice=.5):20.2f} m")
```
```out
robot speed    needed distance    with an AI camera that needs 0.5 s to notice
  2.00 m/s         1.34 m                   2.78 m
  1.00 m/s         1.09 m                   2.13 m
  0.50 m/s         0.97 m                   1.81 m
  0.25 m/s         0.90 m                   1.64 m
```

The surprise: even for the fast robot the biggest part of the distance is **your own walk**, not the robot's. And each tenth of a second of thinking costs 16 centimetres of floor plus the robot's part. A slow clever camera needs more room than a quick simple scanner.

## How hard may it touch?

For the fourth way there are tables: how much force can a hand, a chest, a face bear without injury? From them follows a highest speed. Skin and muscles are treated as a spring:

```formula
highest speed = allowed force ÷ √( stiffness × common mass )
```

```python
import numpy as np
body = {"hand, fingers": (280, 75_000, .6), "chest": (280, 25_000, 40), "back of the hand held against a table": (140, 75_000, 1e9)}
def top_speed(force, stiff, m_body, m_robot): return force / np.sqrt(stiff / (1 / m_body + 1 / m_robot))
print(f"{'moving part of the robot:':40s}" + "".join(f"{m:9d} kg " for m in (2, 6, 20)))
for name, (f, k, mb) in body.items():
    print(f"{name:40s}" + "".join(f"{top_speed(f, k, mb, m):9.2f} m/s" for m in (2, 6, 20)))
```
```out
moving part of the robot:                       2 kg         6 kg        20 kg
hand, fingers                                1.50 m/s     1.38 m/s     1.34 m/s
chest                                        1.28 m/s     0.78 m/s     0.48 m/s
back of the hand held against a table        0.36 m/s     0.21 m/s     0.11 m/s
```

*(Values as commonly quoted from ISO/TS 15066. For real work buy the current standard and **measure** with a force sensor. A calculation is not a proof.)*

Look at the last line: a hand that cannot get away is in far greater danger than a free one. That is why **squeezing** is worse than bumping, and why builders leave gaps of more than 25 mm for fingers and more for heads. And a sharp tool changes everything: no table allows a knife.

## Two ears hear better than one

How do you make a stop button that *really* works? One wire can break. One chip can hang. So safety parts are built twice, and the two halves watch each other:

```python
rng = np.random.default_rng(1)
def years_until_danger(channels, tests_per_year, fail_per_year=.05, seen=.0, n=200_000):
    """Danger = all channels are broken at the same time and nobody has noticed. Share of machines per year."""
    interval = 1 / tests_per_year
    broke = rng.exponential(1 / fail_per_year, (n, channels))      # when does each channel fail, in years after the last test
    hidden = rng.random((n, channels)) >= seen                      # was the failure noticed at once?
    return np.mean(np.all((broke < interval) & hidden, axis=1)) / interval
print(f"one channel, tested once a year:                  {1e2 * years_until_danger(1, 1):7.3f} of 100 machines per year")
print(f"two channels, tested once a year:                 {1e2 * years_until_danger(2, 1):7.3f}")
print(f"two channels that notice 90% of failures at once: {1e2 * years_until_danger(2, 1, seen=.9):7.3f}")
```
```out
one channel, tested once a year:                    4.916 of 100 machines per year
two channels, tested once a year:                   0.250
two channels that notice 90% of failures at once:   0.004
```

The magic is not only *two*, but **noticing**. A broken half that nobody knows of turns "two" silently into "one". Engineers give such systems a grade: *performance level* (PL a to e) or *safety integrity level* (SIL 1 to 4). A typical demand for robots is PL d with two channels.

One enemy defeats all counting: **the same mistake in both halves**. The same software bug, the same water in the same plug. Therefore one likes to use two *different* kinds.

## And what about AI?

Here is the honest problem. A normal safety program is 200 lines long and can be checked line by line. A network has a billion numbers, and nobody can prove what it will do tomorrow.

The answer of today is a building with two rooms:

```layers
The clever room | networks, planning, language | may be wrong
The gate | small, simple, checked: speed, force, area, distance | says no
The safe stop | hardware, two channels | works without any software
```

The clever part *proposes*. The simple part *permits*. You saw the same idea with the language model in chapter 68. A robot of this kind can be useful although its brain is not perfect, because its mistakes have been fenced in.

Walking robots make it harder: **switching off is not safe.** A humanoid without power falls on the child beside it. It needs a safe way to sit down. This is why there is a new standard in the making for robots that must balance actively.

## The names of the rules

| Name | About |
|---|---|
| **ISO 12100** | how to do a risk assessment |
| **ISO 10218** (parts 1 and 2, new edition 2025) | industrial robots and their cells, now including work beside people |
| **ISO/TS 15066** | limits for touching; its content went into the new ISO 10218 |
| **ISO 13849, IEC 62061** | how trustworthy a safety circuit must be |
| **ISO 13482** | service and personal robots |
| **ISO 3691-4** | driverless industrial trucks |
| **[ISO 25785-1](https://www.iso.org/standard/91469.html)** | robots that must balance, such as humanoids: **still a draft in 2026** |
| **ISO 26262, ISO 21448** | cars: faults, and dangers without any fault |

You need not know them by heart. You need to know that they exist and *when to call the person who knows them*.

## Halos

**Halos** is NVIDIA's name for its safety system. It began with cars and now has a branch for [robots](https://www.nvidia.com/en-us/ai-trust-center/halos/robotics/):

- **Hardware:** a computer (*IGX Thor*) with an own *safety island*: a small separate part of the chip that watches the big part and keeps running when the big part hangs.
- **System software** that is built for safety certification.
- **Outside-in safety:** cameras on the ceiling see round the corner and warn or stop robots which cannot see a person yet.
- **An inspection laboratory** which checks how companies connect the parts, and whether documents and tests are complete.

::: warn A certified part is not a safe robot
You can build a dangerous robot from safe parts only. Safety is a property of the **whole**: tool, workpiece, place, people, speed. A new gripper means a new assessment.
:::

::: key Words that experts use
- **Emergency stop:** the red button, pressed by a person. **Protective stop:** the machine stops by itself because somebody comes too near.
- **Redundancy:** two of something in case one breaks. **Fail-safe:** when it breaks, it breaks to the safe side. A brake that is held *open* by electricity closes when the cable is torn.
- **Cobot** (collaborative robot): an arm that is made for work near people. But the *whole* task must be safe: a gentle cobot with a knife in its hand is not a gentle cobot.
:::

::: nv Test the dangerous things where nobody gets hurt
In Isaac Sim you can let a thousand simulated people walk into the way of a robot: running, stumbling, carrying a box that hides their face. It does not prove safety. But it finds stupid mistakes before the first real person comes near, and it shows for which situations the real test must be made.
:::

::: try The kitchen inspector
Take a sheet of paper and make a risk table of your kitchen: knife, hot pan, wet floor, open cupboard door. For each: how bad, how often, can one avoid it? Then find for each the best measure *in the right order*: remove, protect, warn. You will probably move one thing this evening.
:::

::: job
**"Is your robot safe?"** Never answer "yes". Answer: *for this task, in this place, with these people, we found these dangers; here is what we did about each; here are the measurements; this risk is left, and this is who decided that it is acceptable.* If you can name the difference between the clever part and the safe part of your design, you have said the most important thing.
:::

::: can
- I can tell safety, security and reliability apart.
- I can name the order: remove, protect, warn.
- I can calculate a safety distance and say what thinking time costs.
- I can explain two channels and why noticing matters.
- I can explain how to use AI in a robot without trusting it blindly.
:::

::: quiz
Q: A new camera with AI notices people 0.4 s later than the old scanner. What must change?
A: The safety distance grows: 0.4 s times the walking speed (1.6 m/s) is 64 cm, plus the way of the robot in this time.
Q: Why is being squeezed more dangerous than being bumped?
A: A free hand can move away and takes up less force. A trapped one must take it all.
Q: Two channels, but nobody notices when one is broken. What is the problem?
A: After the first hidden failure it is a system with only one channel.
Q: Why is "power off" not a safe state for a humanoid?
A: It falls. It needs a controlled way to sit or lie down.
:::
