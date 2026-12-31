# Imitation learning: watch me, then do it
> For many tasks it is easier to show than to explain, and much easier than to invent a reward.

::: story Grandmother's dough
"How much water?" asks Tara. "Enough," says grandmother. "How long do you knead?" "Until it feels right."

No recipe helps. So Tara stands next to her, puts her hands on grandmother's hands and moves with them. After ten doughs her hands know it. She still cannot say it in words.
:::

## Behaviour cloning: the simplest idea

A human steers the robot (with a second small arm, a VR headset or a 3D mouse) and we write down: *what the robot saw → what the human did.* Then it is ordinary supervised learning (chapter 29):

```flow
Demonstrate | 50 to 500 times: "pick the cup"
Write down | pictures, joint angles, actions, time stamps
Train | what would the human have done here?
Run | the network steers
```

It works surprisingly well, and it has one famous disease.

## The disease: small mistakes grow

The network makes a tiny mistake. Now the picture looks a little different from all demonstrations. So the next mistake is a bit larger. And so on, until it is in a place that no human ever showed.

```python
import numpy as np
rng = np.random.default_rng(0)
# A narrow path: stay near 0. The expert pulls back to 0, and only ever visited places near 0.
def expert(x): return -0.5 * x
def show(n, spread): x = rng.normal(0, spread, n); return x, expert(x) + rng.normal(0, .01, n)
def clone(x, y):                                       # learns from its neighbours; knows nothing far away
    def policy(s):
        w = np.exp(-((x - s) / .05)**2)
        return (w @ y) / (w.sum() + 1e-3)
    return policy
def drive(policy, steps=100, push=0.12):
    s, worst = 0.0, 0.0
    for _ in range(steps):
        s = 1.05 * s + policy(s) + rng.normal(0, push)  # the world pushes away, and is a bit unstable
        worst = max(worst, abs(s))
        if worst > 3: return False
    return True
x, y = show(200, 0.05)
bc = clone(x, y)
print(f"clone of clean demonstrations: stays on the path in {np.mean([drive(bc) for _ in range(300)]) * 100:.0f}% of runs")

# DAgger: let the CLONE drive, and ask the expert what would have been right there
for round_ in range(3):
    seen, s = [], 0.0
    for _ in range(300):
        seen.append(s); s = 1.05 * s + bc(s) + rng.normal(0, .12)
        if abs(s) > 3: s = 0.0
    x = np.r_[x, seen]; y = np.r_[y, expert(np.array(seen))]
    bc = clone(x, y)
print(f"after 3 rounds of DAgger     : stays on the path in {np.mean([drive(bc) for _ in range(300)]) * 100:.0f}% of runs")
```
```out
clone of clean demonstrations: stays on the path in 17% of runs
after 3 rounds of DAgger     : stays on the path in 100% of runs
```

**DAgger** (dataset aggregation): let the student drive, and let the teacher say what would have been right in the *student's* mistakes. The practical version: a human watches and takes over when things go wrong, and exactly these rescues become the most valuable training data.

::: key
Show not only perfection. **Show how to come back from mistakes.** A demonstration in which you miss, correct and succeed is worth more than five perfect ones.
:::

## The second disease: the average of two good answers

A tree stands in the way. Half of the demonstrations pass on the left, half on the right. The average: **straight into the tree.**

```python
ways = np.r_[rng.normal(-1, .1, 100), rng.normal(1, .1, 100)]          # left or right of the tree at 0
print(f"a network that learns the average steers to {ways.mean():+.2f}  (the tree stands at 0!)")
print(f"how many humans went there: {np.sum(np.abs(ways) < .5)}")
```
```out
a network that learns the average steers to -0.01  (the tree stands at 0!)
how many humans went there: 0
```

A network with a squared loss learns the average. We need networks that can say *"left **or** right"*. This is why the modern methods exist:

| Method | Idea |
|---|---|
| **ACT** (Action Chunking Transformer) | predict a whole **chunk** of the next 50 to 100 actions at once; a hidden "style" number chooses between ways |
| **Diffusion Policy** | start with noise, and clean it step by step until a good movement appears |
| **Flow matching** | like diffusion, but learns a straight stream from noise to action; fewer steps, faster |
| Tokens | cut actions into words and predict them like a language model |

## Chunks: do not think after each step

Humans do not decide "0.02 seconds to the left" fifty times. They decide "now grasp". A chunk policy predicts, for example, the next 1 second. Advantages: smoother, fewer decisions in which mistakes can grow, and slow big networks have enough time. The price: for a moment the robot is blind. So: predict 50, execute 20, predict again, and blend the seams.

## Diffusion in tiny

Show a network demonstrations with noise on top, and ask: *which direction leads back to a real movement?* Then start from pure noise and walk along these arrows. We can even calculate the arrows for our tree example without a network:

```python
data = ways
def arrow(x, sigma):                                     # direction to the data, seen through fog of width sigma
    w = np.exp(-(x[:, None] - data)**2 / (2 * sigma**2)); w /= w.sum(1, keepdims=True)
    return (w @ data - x) / sigma**2
x = rng.normal(0, 2, 1000)                               # 1000 random starts
sigmas = np.geomspace(2, .05, 40)
for a, b in zip(sigmas, np.r_[sigmas[1:], 0]):           # the fog lifts step by step
    x = x + (a**2 - b**2) * arrow(x, a) + (rng.normal(0, 1, 1000) * np.sqrt(b**2 * (a**2 - b**2)) / a if b else 0)
print(f"left of the tree {np.mean(x < -.5) * 100:.0f}%, right {np.mean(x > .5) * 100:.0f}%, into the tree {np.mean(np.abs(x) <= .5) * 100:.1f}%")
```
```out
left of the tree 51%, right 49%, into the tree 0.0%
```

From noise came decisions: some left, some right, (nearly) nobody into the tree. That is the heart of picture generators and of modern robot policies.

## How to record good demonstrations

- One **clear strategy**. Do not mix five styles at the start.
- Vary what will vary later: places, light, objects, height.
- Smooth, not too fast; no long thinking pauses, because the robot learns the pauses too.
- Same cameras in training and use. Mark their places on the table.
- Throw away bad ones. **50 clean demonstrations beat 200 messy ones.**
- Include corrections.

A common format is **LeRobot**: videos plus tables with states and actions. Many tools read it, so your data stays useful.

## Imitation or reinforcement?

| | Imitation | Reinforcement |
|---|---|---|
| Needs | demonstrations | a simulator and a reward |
| Great for | hands, kitchens, many tasks | legs, balance, dexterity, speed |
| Limit | rarely better than the teacher | reward design, sim-to-real |

Best of both: start with imitation, then improve with reinforcement.

::: key Words that experts use
- **Teleoperation:** a person moves the robot from a distance: with a second small arm, with a controller, with gloves or with VR glasses. It is the most important source of good demonstrations.
:::

::: nv
**Isaac Lab Mimic** takes a few human demonstrations and creates many new ones by moving and stitching the pieces for new object places. **Isaac Teleop**, now part of the open project **Isaac Capture**, records demonstrations with headsets, gloves and other devices. The recordings then feed models such as **GR00T** (chapter 47).
:::

::: job
**"Your cloned policy works 90% in the lab and 40% on a new table."** The training data did not cover it. First collect failures, sort them (light? height? object place? speed?), add 20 to 50 demonstrations exactly there, including rescues, add picture augmentation, and measure again on **fixed** test scenes. Not: "a larger network".
:::

::: can
- I can explain behaviour cloning in one sentence.
- I can explain why mistakes grow, and how DAgger helps.
- I can explain the tree problem, and which methods solve it.
- I can list five rules for good demonstrations.
:::

::: quiz
Q: What is distribution shift in behaviour cloning?
A: The robot gets into situations that the demonstrations never showed, so its guesses become bad.
Q: Why does the average of good actions fail?
A: Between two good ways there may be an obstacle. The average is a way that nobody took.
Q: Why do modern policies predict chunks?
A: Smoother movement, fewer moments for mistakes to grow, and time for slow, large networks.
Q: What does a diffusion policy start from when it runs?
A: From random noise, which it cleans step by step into an action sequence.
Q: Which demonstrations are the most valuable?
A: Those that show how to come out of a mistake.
:::
