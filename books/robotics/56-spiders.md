# Six legs, eight legs, a hundred legs
> Slow, calm and hard to stop. With enough legs you can lose one and still get home.

::: story The visitor in the bathtub
A spider sits in the bathtub. Tara does not scream; she counts. "Eight legs. How does it know which one to move?"

They watch. Some legs move, the others stand. Then they change. The body glides forward as if on rails.

"There are always enough feet on the floor," says Tara. "It could stop at any moment and take a photo."

"That," says grandfather, "is exactly why people send such robots to volcanoes." He helps the spider out with a sheet of paper.
:::

## Why more legs?

| | 4 legs | 6 legs | 8 and more |
|---|---|---|---|
| Can walk with 3 feet always on the floor | only slowly, one leg at a time | yes, **half of the legs at once** | yes, easily |
| Lose one leg | trouble | goes on | hardly notices |
| Motors (3 per leg) | 12 | 18 | 24 and more |
| Weight, price, repairs | good | medium | high |
| Best at | speed and strength | calm walking on rough ground | very uneven ground, climbing |

**Six** is the magic number. Lift three legs, the other three still make a triangle. That is why nature built insects with six legs, and builders love the **hexapod**.

## One leg: hip, knee, foot

A spider leg has three joints. The first turns the whole leg left and right, seen from above. The other two are the arm with two links from chapter 12.

```python
import numpy as np
a1, a2, a3 = 0.03, 0.07, 0.11                   # coxa, femur, tibia: the names of insect leg parts
def spider_ik(p):
    x, y, z = p
    yaw = np.arctan2(y, x)
    r = np.hypot(x, y) - a1                     # how far out, after the first short piece
    d = np.hypot(r, z)
    lift = np.arctan2(z, r) + np.arccos((a2**2 + d**2 - a3**2) / (2 * a2 * d))      # knee points up
    knee = np.arccos((a2**2 + a3**2 - d**2) / (2 * a2 * a3)) - np.pi
    return yaw, lift, knee
def spider_fk(q):
    yaw, lift, knee = q
    r = a1 + a2 * np.cos(lift) + a3 * np.cos(lift + knee)
    return np.array([r * np.cos(yaw), r * np.sin(yaw), a2 * np.sin(lift) + a3 * np.sin(lift + knee)])
foot = np.array([0.12, 0.03, -0.06])
q = spider_ik(foot)
print("angles:", np.round(np.degrees(q), 1), " check:", np.round(spider_fk(q), 4))
```
```out
angles: [  14.    37.9 -107.5]  check: [ 0.12  0.03 -0.06]
```

The knee is *higher* than the body. That gives the typical spider look, and it has a reason: low belly, feet far outside, impossible to tip over.

## Gaits of six

Three famous rhythms. `#` is a foot on the floor:

- **Tripod:** three feet stand, three swing. Fast.
- **Ripple:** always four or so on the floor.
- **Wave:** one foot after the other, from back to front. Very safe.

How safe? We measure the **stability margin**: how far is the plumb line of the body from the edge of the area between the feet? A trick to calculate it: look into 360 directions; in each one, how far does the furthest foot reach? The *weakest* direction counts.

```python
home = np.array([[.12, .12], [0, .16], [-.12, .12], [.12, -.12], [0, -.16], [-.12, -.12]])     # L1 L2 L3 R1 R2 R3
names = ("L1", "L2", "L3", "R1", "R2", "R3")
gaits = {"tripod": (1 / 2, [0, .5, 0, .5, 0, .5]),
         "ripple": (2 / 3, [4/6, 2/6, 0, 1/6, 5/6, 3/6]),
         "wave":   (5 / 6, [2/6, 1/6, 0, 5/6, 4/6, 3/6])}
angle = np.radians(np.arange(360)); look = np.c_[np.cos(angle), np.sin(angle)]
def margin(feet): return (feet @ look.T).max(axis=0).min()      # negative = the robot tips over
def worst(duty, offset, stride=0.06, legs=range(6), shift=(0, 0)):
    low = 9.9
    for t in np.arange(0, 1, 0.01):
        phase = (t - np.array(offset)) % 1
        stand = [i for i in legs if phase[i] < duty]
        feet = np.array([home[i] + [stride * (0.5 - phase[i] / duty), 0] for i in stand]) - shift
        low = min(low, margin(feet))
    return low
swing = 0.25                                    # a leg needs 0.25 s through the air
for name, (duty, off) in gaits.items():
    speed = 0.06 * (1 - duty) / (duty * swing)
    print(f"{name}: {100 * speed:4.1f} cm/s, worst margin {100 * worst(duty, off):.1f} cm")
    for n, o in zip(names, off):
        print("   ", n, "".join("#" if ((k / 24 - o) % 1) < duty else "." for k in range(24)))
```
```out
tripod: 24.0 cm/s, worst margin 3.6 cm
    L1 ############............
    L2 ............############
    L3 ############............
    R1 ............############
    R2 ############............
    R3 ............############
ripple: 12.0 cm/s, worst margin 5.8 cm
    L1 ########........########
    L2 ........################
    L3 ################........
    R1 ....################....
    R2 ############........####
    R3 ####........############
wave:  4.8 cm/s, worst margin 6.9 cm
    L1 ####....################
    L2 ....####################
    L3 ####################....
    R1 #################...####
    R2 ############....########
    R3 #########...############
```

There it is, the trade of all walking machines: **speed against safety**. An insect in a hurry uses the tripod. An insect on a shaking leaf uses the wave.

## Losing a leg

Now the great moment of the spider robots. Leg R2 breaks off. What happens?

```python
five = [0, 1, 2, 3, 5]                          # R2 is gone
slow = [3/5, 2/5, 1/5, 0, 0, 4/5]               # one leg after the other, five legs
print(f"tripod, as if nothing happened : {100 * worst(1/2, gaits['tripod'][1], legs=five):+5.1f} cm")
print(f"one leg at a time              : {100 * worst(4/5, slow, legs=five):+5.1f} cm")
print(f"the same, body 3 cm to the left: {100 * worst(4/5, slow, legs=five, shift=(0, .03)):+5.1f} cm")
print(f"the same, shorter steps        : {100 * worst(4/5, slow, legs=five, shift=(0, .03), stride=.03):+5.1f} cm")
```
```out
tripod, as if nothing happened : -12.0 cm
one leg at a time              :  +0.6 cm
the same, body 3 cm to the left:  +2.7 cm
the same, shorter steps        :  +2.4 cm
```

A negative number means: it tips. The robot must do three things: **change the rhythm, lean to the healthy side, make smaller steps**. Exactly what a person with a hurt foot does. And this idea is bigger than spiders: *a robot should know what it can still do when a part is broken.* In chapter 28 we called it a graceful failure.

## No boss for the legs

Does an insect have one brain part that commands all legs? Mostly not. Each leg follows small rules with its neighbours:

1. While the leg behind me is in the air, I stay on the floor.
2. When the leg behind me has just landed, I may lift.
3. If I carry too much, I stay.

From such rules all gaits above *appear by themselves*, and change with the speed. Engineers call it **decentralised control**. It is robust, because no single part is the boss. You meet the idea again with swarms in chapter 65.

## Eight legs and a surprise

::: fun Spiders are hydraulic
A spider has muscles to bend its legs. To stretch the two most important joints it has none! It pumps body fluid into the leg, like a digger. That is why a dead spider curls up: the pressure is gone.
:::

Eight legs give more feet for climbing. Some robots climb with suction cups, some with magnets on steel, some with tiny hooks on rough walls, some with materials like the feet of geckos, which stick without any glue. For a climbing robot the question changes from *"will I tip?"* to *"will each foot hold?"*: test each foot by pulling before you trust it.

**Centipedes** and robots with many equal parts go one step further. The single leg may miss its step. There are many others. On very rough ground this can be easier than a clever leg.

## Learning to walk with six legs

Everything from chapter 55 works: rewards, curriculum, teacher and student. Differences:

- Eighteen joints: a bigger space to explore. A small reward for the tripod rhythm helps at the beginning. Researchers did this and [moved the policy to a real hexapod](https://arxiv.org/abs/2511.03167) that walked without a camera.
- The front legs can work as **arms** while four legs stand: [pushing heavy objects with a six-legged robot](https://arxiv.org/pdf/2509.23651) is a fresh research topic.
- The dream: [one policy for any number of legs](https://arxiv.org/html/2603.09147v1).

## Is a hexapod a good first walking robot?

Yes! It does not fall, small servos are enough, there are many open plans, and you learn IK, gaits and timing. The honest drawback: 18 servos need a strong battery, and cheap servos wear out. Chapter 69 helps you count.

::: key Words that experts use
- **CPG** (central pattern generator): a small rhythm maker, one per leg, coupled with its neighbours. Real insects have such circuits. The brain only says "faster" or "left", the rhythm comes by itself.
:::

::: try A spider on the kitchen table
Take six coins as feet and a card as body. Move the coins in the tripod rhythm. After each step check: is the middle of the card between the three standing coins? Now take one coin away and find a rhythm that still works.
:::

::: nv
You can bring any legged body into Isaac Lab: describe it as URDF or USD, import it (chapter 41), copy the task of a robot dog, change the names of the feet and the first pose, and train. A hexapod is a very good exercise, because the first policy stands almost by itself, and you see at once which reward does what.
:::

::: job
**"Your robot loses one of its legs or motors in the field. What should the software do?"** Notice it (wished against measured angle, current), tell the higher floors, switch to a safe pose, change the gait and the limits for speed and load, go to the nearest safe place and report. Then the clever addition: train or test these cases in simulation *before* they happen, with a list of broken-part scenarios.
:::

::: can
- I can explain why six legs are the smallest number for a fast walk that is always stable.
- I can describe tripod and wave gait with my fingers on the table.
- I can explain the stability margin.
- I can list three things a robot does after losing a leg.
:::

::: quiz
Q: How many feet stand in the tripod gait, and why is that enough?
A: Three. They form a triangle that contains the plumb line of the body.
Q: Why is the wave gait slower than the tripod gait?
A: Only one leg swings at a time, so each leg waits long until its next turn.
Q: A six-legged robot loses a middle leg and keeps the tripod gait. What happens?
A: For half of the time only two feet stand; the body tips to the side of the missing leg.
Q: What does decentralised control mean?
A: No central boss gives all commands; each leg follows simple rules with its neighbours, and the gait appears from them.
Q: Why does a dead spider curl up?
A: It stretches its legs with fluid pressure. Without pressure only the bending muscles are left.
:::
