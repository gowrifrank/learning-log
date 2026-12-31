# Reinforcement learning: learning by trying
> No teacher, no right answers. Only "better" and "worse". Dogs learn like this, and robots do too.

::: story Teaching a dog to sit
Tara cannot explain "sit" to a dog. So she waits. The dog jumps, barks, turns around, sits by accident. *Biscuit!* It jumps, barks, sits. *Biscuit!* After a day it sits at once and looks at the biscuit bag.

One day Tara gives a biscuit whenever the dog *starts to sit down*. The clever dog now goes down and up, down and up, down and up... It found a better business. **You get what you reward, not what you mean.**
:::

## The words

```flow
State s | what the robot knows: angles, speeds, goal
Action a | what it does: target angles
World | physics answers
Reward r | one number: +1 closer, −10 fallen
~ next state, and again
```

- **Policy** π: the brain, state → action.
- **Episode**: one try from the start to the end.
- **Return**: all rewards of an episode added up, with later ones counting a bit less (**discount** γ, for example 0.99).
- **Value** V(s): "how much return can I expect from here?"

## Q-learning: a table of experience

A small world: Bolt stands in a corridor with 6 fields. At field 5 is the charger (+10), field 0 is a stairway down (−10). Each step costs −0.1.

For each state and action we keep one number **Q**: *how good is it to do this here?* After each step we correct it a little:

```formula
Q(s, a) ← Q(s, a) + α · ( r + γ · max Q(s′, ·) − Q(s, a) )
```

*Read it aloud: move my old opinion a little towards "what I got now + the best that I expect next".*

```python
import numpy as np
rng = np.random.default_rng(0)
Q = np.zeros((6, 2))                                    # 6 places, 2 actions: 0 = left, 1 = right
for episode in range(500):
    s = 2
    while s not in (0, 5):
        a = rng.integers(2) if rng.random() < 0.2 else int(Q[s].argmax())     # sometimes try something new
        s2 = s + (1 if a else -1)
        if rng.random() < 0.1: s2 = s                    # the wheel slips
        r = 10 if s2 == 5 else -10 if s2 == 0 else -0.1
        future = 0 if s2 in (0, 5) else Q[s2].max()
        Q[s, a] += 0.1 * (r + 0.95 * future - Q[s, a])
        s = s2
for s in range(1, 5): print(f"field {s}: left {Q[s,0]:6.2f}  right {Q[s,1]:6.2f}  -> {'right' if Q[s].argmax() else 'left'}")
```
```out
field 1: left  -5.22  right   8.07  -> right
field 2: left   7.62  right   8.68  -> right
field 3: left   8.15  right   9.24  -> right
field 4: left   8.73  right   9.91  -> right
```

Nobody told Bolt where the charger is. The good news travelled **backwards** from field 5 to field 1, a little in each episode.

**Exploration or exploitation?** 20% of the time Bolt tries something random. Without it, it would stay with the first thing that worked a bit. You know it from restaurants: always the favourite dish, or sometimes a new one?

## Policy gradient: for real robots

A robot has endless states and smooth actions; no table can hold them. So a **network** is the policy, and gives for each action a middle and a width: "about 0.3, ± 0.1". Then:

1. Try things with this small randomness.
2. Actions that went **better than expected** become more likely. Others less likely.

"Better than expected" is the **advantage**: what I got minus what the *critic* (a second network that learns V) expected. This pair is called **actor-critic**. The most popular recipe is **PPO**: it does the same, but never lets the policy change too much in a single update. *Small, safe steps.*

```formula
advantage = what really came − what I expected
```

Here a tiny version teaches the pendulum of chapter 14 to go to a target angle, without knowing any physics:

```python
def rollout(theta, sigma, n=256, steps=60, dt=0.05, noise=True):
    """n pendulums at the same time. The policy: torque = theta · features + a little noise"""
    q, w = rng.uniform(-1, 1, n), np.zeros(n)
    goal, total, F, E = rng.uniform(-1, 1, n), np.zeros(n), [], []
    for _ in range(steps):
        f = np.stack([goal - q, -w, np.sin(q), np.ones(n)], 1)
        e = rng.normal(0, 1, n) * noise
        u = np.clip(f @ theta + sigma * e, -8, 8)
        w += (u - 1.0 * 9.81 * .5 * np.sin(q) - .05 * w) / .25 * dt; q += w * dt
        total += -((goal - q)**2 + 0.02 * w**2 + 0.001 * u**2)
        F.append(f); E.append(e)
    return total / steps, np.array(F), np.array(E)

theta, sigma = np.zeros(4), 0.6
for it in range(301):
    ret, F, E = rollout(theta, sigma)
    adv = (ret - ret.mean()) / (ret.std() + 1e-8)                  # better than expected?
    grad = np.einsum("tn,tnf,n->f", E, F, adv) / len(ret) / sigma
    theta = theta + 0.12 * grad / (np.linalg.norm(grad) + 1e-8)    # small safe steps
    if it % 100 == 0: print(f"round {it:>3}: score {rollout(theta, 0, noise=False)[0].mean():7.3f}  theta {np.round(theta, 1)}")
```
```out
round   0: score  -0.479  theta [0.1 0.  0.  0. ]
round 100: score  -0.147  theta [ 2.9  1.4  0.4 -0.1]
round 200: score  -0.077  theta [ 4.9  1.9  2.6 -0.5]
round 300: score  -0.053  theta [6.  1.8 3.5 0. ]
```

Look at the learned numbers: the first is a **P gain**, the second a **D gain**, and the third is becoming **gravity compensation** (full compensation would be 4.9). Learning by trying has discovered chapters 15 and 16 again!

## Why thousands of robots at once?

This learner needs an enormous number of tries. One real robot would need years and a truck of spare parts. A graphics card runs 4,096 robots together:

```python
for robots in (1, 100, 4096):
    print(f"{robots:>5} robots, 50 decisions per second: 100 million tries take {100e6 / 50 / robots / 3600:8.1f} hours of robot time")
```
```out
    1 robots, 50 decisions per second: 100 million tries take    555.6 hours of robot time
  100 robots, 50 decisions per second: 100 million tries take      5.6 hours of robot time
 4096 robots, 50 decisions per second: 100 million tries take      0.1 hours of robot time
```

And because simulation runs faster than real time, walking on flat ground is learned in minutes.

## Reward design: the real work

A typical reward for walking:

| Part | Sign | Meaning |
|---|---|---|
| follow the wished speed | + | the goal itself |
| body upright, right height | + | posture |
| torque², joint acceleration | − | save energy, be soft |
| change of action | − | do not shake |
| foot slides, knee touches | − | walk properly |
| fallen | − and end | do not do that |

::: warn Reward hacking
Famous true stories: a boat in a racing game that drives in circles to collect points and never finishes. A robot hand that holds itself between camera and object, so that it *looks* as if it was grasping. **Watch videos of your policy, not only the curve.** A rising reward proves that the reward rises. Nothing else.
:::

## A short map of the methods

| Method | Learns from | Typical use |
|---|---|---|
| Q-learning, DQN | table or network for Q, few discrete actions | games |
| **PPO** (on-policy) | only fresh experience | thousands of simulated robots |
| **SAC, TD3** (off-policy) | also old experience from a memory | few robots, real hardware |
| Model-based (Dreamer) | imagines the future in a learned model | few real tries |
| Offline RL | a fixed pile of data | when trying is forbidden |

**Teacher and student**: the teacher policy sees everything in simulation (exact friction, height of each stone) and learns quickly. Then a student, that only gets real sensors, copies the teacher. A standard trick for walking on rough ground.

::: nv
**Isaac Lab** is made for this chapter: you describe observations, actions, rewards and resets, and it runs thousands of environments on the graphics card with ready PPO libraries (rsl_rl, rl_games, skrl). Chapter 43 builds such an environment line by line.
:::

::: job
**"Your walking policy vibrates on the real robot."** (1) Penalty for action change was too small; (2) no delay or noise in simulation, so it learned to be nervous; (3) gains or motor limits differ; (4) no filter on the actions. Measures: add delay, noise, motor model, raise the smoothness penalty, compare recorded joint curves of simulation and robot. Naming the *measurement* before the cure is a plus.
:::

::: can
- I can explain state, action, reward, policy with a dog.
- I can explain the Q update in one spoken sentence.
- I can explain advantage and why PPO takes small steps.
- I can tell a story about reward hacking.
:::

::: quiz
Q: What does γ = 0.99 mean?
A: A reward one step later counts 99% of a reward now; far future counts less and less.
Q: Why must the robot sometimes do something random?
A: To discover actions that are better than what it already knows.
Q: What is the advantage?
A: How much better the result was than the critic expected in this state.
Q: PPO or SAC for 4,096 simulated robots?
A: Usually PPO: fresh data is cheap, and it is simple and stable.
Q: The reward goes up, but the robot looks strange. What do you do?
A: Watch the videos, find the loophole, and repair the reward or add a rule.
:::
