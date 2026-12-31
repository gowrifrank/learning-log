# Hands: the hardest part of the whole robot
> Fingers, tendons, touch, and the feeling that something is about to slip.

::: story The button
Grandfather closes the top button of his shirt while he tells a joke. He does not look.

"Do that again, slowly," says Tara. She watches. Thumb and finger push the edge, the other finger pulls the cloth, the button tilts, slips through, and the thumb catches it.

"That's eight different things!" she says.

"Is it? I never noticed," says grandfather. "Ask me to play chess, and I must think. Ask me to button a shirt, and I don't know how I do it. For a computer it is just the other way round."

This upside-down rule has a name: **Moravec's paradox**. What is easy for a child is hard for a robot.
:::

## What a hand is made of

Your hand has 27 bones and more than 20 ways to move. Most of its muscles are not even in the hand: they sit in the forearm and pull on long tendons. Touch the inside of your forearm and wiggle your fingers.

| Robot hand | Ways to move | Good for |
|---|---|---|
| Two-finger gripper | 1 | nine out of ten jobs in a factory |
| Suction cup | 0 | flat boxes, glass, foil |
| Three-finger gripper | 3 to 10 | round and odd things |
| Human-like hand | 6 to 22 | tools made for people, turning a thing in the hand |

**Take the simplest hand that can do the job.** Every finger brings motors, cables, weight, price, and things that break.

Where do the motors go?

- **In the fingers:** simple to build and to simulate, but thick and heavy fingers.
- **In the palm or the forearm, with tendons:** slim and fast fingers, but tendons stretch, rub and must be tightened.
- **Fewer motors than joints (underactuated):** one tendon closes the whole finger, and it wraps itself around whatever is there. Clever, cheap, and hard to steer exactly.

## Open hands you can print

A few years ago a research hand cost as much as a car. Today several laboratories publish everything: parts list, printed parts, code.

| Hand | About | Price as reported by its makers |
|---|---|---|
| [LEAP Hand](https://leaphand.com/) | motors in the fingers, used in many learning papers | about 2,000 dollars |
| [ORCA](https://arxiv.org/abs/2504.04259) | tendons, joints that pop out instead of breaking, touch sensors | below 2,000 Swiss francs |
| [CRAFT](https://arxiv.org/abs/2603.12120) | soft and stiff parts mixed | below 600 dollars |
| [Ruka-v2](https://arxiv.org/abs/2603.26660) | tendons, with wrist and fingers that spread | open design |
| [MIDAS](https://arxiv.org/abs/2607.14487) | open design with touch | open design |

Prices change; look at the page before you plan.

## The secret: few patterns, many grips

Twenty joints sound like twenty decisions. But your fingers do not move alone. When you reach for a cup, all fingers curl *together*. Scientists recorded people who gripped many things and found that **a handful of patterns explains nearly all hand shapes**. They are called **synergies**.

Finding such patterns is a job for PCA: *principal component analysis*. It asks: in which direction do the data vary most? And after that? Here with a made-up hand of 15 joints:

```python
import numpy as np
rng = np.random.default_rng(3)
fist   = np.tile([.9, 1.0, .7], 5)                              # all fingers curl
pinch  = np.concatenate([[1, .8, .6], [1, .8, .6], np.zeros(9)]) # only thumb and first finger
spread = np.repeat([-.6, -.3, 0, .3, .6], 3)                    # fingers go apart
grips = (rng.uniform(0, 1, (400, 1)) * fist + rng.uniform(0, 1, (400, 1)) * pinch
         + rng.uniform(-.5, .5, (400, 1)) * spread + rng.normal(0, .04, (400, 15)))
mean = grips.mean(0)
U, S, V = np.linalg.svd(grips - mean, full_matrices=False)
share = np.cumsum(S**2) / np.sum(S**2)
for k in (1, 2, 3, 4):
    back = mean + (grips - mean) @ V[:k].T @ V[:k]              # keep only k numbers, rebuild all 15 joints
    print(f"{k} patterns explain {100 * share[k-1]:5.1f}%   typical joint error {np.degrees(np.sqrt(np.mean((back - grips)**2))):4.1f}°")
```
```out
1 patterns explain  71.6%   typical joint error  9.5°
2 patterns explain  96.3%   typical joint error  3.4°
3 patterns explain  98.7%   typical joint error  2.0°
4 patterns explain  98.8%   typical joint error  1.9°
```

Fifteen joints, but three numbers are nearly enough. A robot that learns in the space of a few patterns has a much smaller search. Many learning systems use this, or let a network find its own patterns.

## Copying your hand

To teach a robot hand, you show it yours: a glove or a camera measures your fingers. But the robot's thumb is longer and its palm wider. If you copy the *angles*, the fingertips miss each other. So one copies the **places of the fingertips** instead and asks inverse kinematics (chapter 12) for the angles. This step is called **retargeting**.

## Feeling

Close your eyes, take a match and light it. Easy. Now with numb, frozen fingers: nearly impossible. Hands without touch are frozen hands.

| Sensor | Idea | Feels |
|---|---|---|
| Motor current | more push needs more current | rough force, for free |
| Force pads | material that changes with pressure | where and how hard |
| Magnetic skin | a magnet in soft rubber moves over a sensor | push and sideways pull |
| **Camera in the finger** (GelSight, DIGIT) | a camera looks at a soft gel from the inside | shape, texture, sliding, in great detail |

## The moment before it slips

You hold a glass with just a little more force than needed. If it begins to slide, you squeeze within a tenth of a second, without thinking. How does a finger know?

A sliding thing **shivers**. The sideways force stops being smooth and starts to tremble. So: watch the quick changes, and squeeze when they become large.

```python
def hold(mu, reflex, weight=4.0, seconds=1.5, dt=.002, seed=0):
    """One object between two finger pads. mu: how grippy it really is. The robot does not know mu."""
    rng = np.random.default_rng(seed)
    squeeze, v, drop, old, worst = 6.0, 0.0, 0.0, None, 0.0
    m = weight / 9.81
    for k in range(int(seconds / dt)):
        limit = 2 * mu * squeeze                                # most friction that both pads can give
        sliding = v > 0 or limit < weight
        friction = limit if sliding else weight
        shiver = rng.normal(0, .25 if sliding else .02)         # a sliding pad trembles
        feel = friction + shiver
        if sliding:
            v = max(0.0, v + (weight - friction) / m * dt); drop += v * dt
        if reflex and old is not None and abs(feel - old) > .15: squeeze += 0.25
        old = feel; worst = max(worst, squeeze)
        if drop > .10: return "dropped", worst
    return f"held, slid {1000 * drop:.1f} mm", worst
for mu in (.5, .3, .2, .1):
    a, b = hold(mu, False), hold(mu, True)
    print(f"grip number {mu}:  without reflex: {a[0]:22s} with reflex: {b[0]}, squeeze {b[1]:.0f} N")
```
```out
grip number 0.5:  without reflex: held, slid 0.0 mm      with reflex: held, slid 0.0 mm, squeeze 6 N
grip number 0.3:  without reflex: dropped                with reflex: held, slid 0.1 mm, squeeze 8 N
grip number 0.2:  without reflex: dropped                with reflex: held, slid 7.0 mm, squeeze 14 N
grip number 0.1:  without reflex: dropped                with reflex: dropped, squeeze 27 N
```

The finger does not need to know how slippery the glass is. It *finds out*, and it does not squeeze much harder than necessary. An egg and an iron bar can be held with the same program.

Look at the last line, too. On something as slippery as wet soap the reflex comes too late: the thing falls faster than the squeeze grows. Then you need another plan: a hand *under* the soap.

## Turning a thing inside the hand

Take a pen and turn it round without using the other hand. The fingers let go and grip again, one after the other, while the rest keeps holding. It is called **in-hand manipulation**.

Nobody could write the rules by hand. It was reinforcement learning with thousands of simulated hands, each with different friction, weight and delay, that first made robot hands turn cubes and pens reliably (chapters 31 and 34). The reward is short: *the thing should turn, and it should not fall*.

::: nv
Isaac Lab contains tasks in which hands (Shadow, Allegro) turn a cube to a wished orientation, with thousands of copies on one GPU. For recording a person's hands with a headset or a glove there is Isaac Capture with ready *retargeters* (chapter 49). For planning grips for many-fingered hands see GraspGen in chapter 45.
:::

::: warn Why hands fail in real life
Not because of clever algorithms. A tendon gets longer. A tiny motor burns when it holds for ten minutes. Dust makes the pads smooth. A cable breaks after 50,000 bends. Ask every hand maker one question first: *how many hours did it run without repair?*
:::

::: job
**"Two-finger gripper or human-like hand for our robot?"** Begin with the list of things it must hold and the tools it must use. Count how many a good two-finger gripper can do (usually most). Compare price, weight at the end of the arm, repair time and speed of learning. Say when the hand wins: tools with triggers, turning in the hand, work places built for people. Propose a gripper changer as the third option.
:::

::: can
- I can explain Moravec's paradox with a button.
- I can explain synergies and what PCA has to do with hands.
- I can explain retargeting and why copying angles fails.
- I can explain how a finger notices sliding.
:::

::: quiz
Q: Where are most of the muscles that move your fingers?
A: In the forearm. They pull by tendons. Many robot hands copy this to keep the fingers slim.
Q: PCA says that three patterns explain 98% of all hand poses. What can you do with that?
A: Steer or learn three numbers instead of all the joints. The search becomes much smaller.
Q: Why does the reflex not need to know the friction?
A: It reacts to the trembling of the first small slide and squeezes until the trembling stops.
Q: What is the first question before you choose a hand?
A: Which things must it hold and which tools must it use? Then take the simplest one that can do it.
:::
