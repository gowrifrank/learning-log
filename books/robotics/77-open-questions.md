# What nobody knows yet
> The end of the book and the edge of the map: open riddles, how to keep up, and a letter.

::: story The edge of the map
On grandfather's old map, behind the last island, there is only white. In tiny letters somebody has written: *Here nobody has been.*

"Were they afraid of the white part?" asks Tara.

"Some were," says grandfather. "The others packed their bags."
:::

## Twelve riddles

These things are not solved at the end of 2026. Whoever solves one of them changes the world a little.

| Riddle | Why it is so hard | Chapters |
|---|---|---|
| **1. Hands that feel** | Skin with thousands of points that survives a year of work. | 64 |
| **2. Reliable, not only impressive** | From 95% to 99.99% is a longer way than from 0 to 95. | 35, 73 |
| **3. Learning from few examples** | A child sees a new door handle once. | 32, 47 |
| **4. Data for robots** | The internet is full of texts and films but not of forces and joint angles. | 35, 48 |
| **5. One brain for all bodies** | A dog, an arm and a drone have different numbers of joints. | 47 |
| **6. Remembering for hours** | "Where did I put the key this morning?" | 47 |
| **7. Contact in simulation** | Cloth, dough, cables, wet things, sand, all fast and right. | 42 |
| **8. Measuring generality** | How does one test "can do everything in a house"? | 35, 49 |
| **9. Energy** | A humanoid works a few hours with one battery, a person all day with two sandwiches. | 54 |
| **10. Proving safety of learned things** | One cannot test each situation. | 51 |
| **11. Knowing what one does not know** | Stop and ask *before* the mistake. | 73 |
| **12. Robots that are truly wanted** | In care, in schools, at home: what helps, what disturbs? | 66, 68 |

You have already built a small version of the ideas behind many of them. Compare the table with the T from chapter 71: which riddle is nearest to your stem?

## How to stay up to date without drowning

Each week there are hundreds of new papers, films and announcements. Nobody can read all this. Build three sieves:

```flow
Sieve 1: Sunday, 20 minutes | titles from a few fixed places
Sieve 2: at most three things | pass 1 from chapter 74
Sieve 3: one thing per month | try it yourself, one evening
Notebook | one line: what, how sure, link, date
```

| Place | What for |
|---|---|
| [arXiv, robotics section](https://arxiv.org/list/cs.RO/recent) | new papers, each working day |
| Conferences: **ICRA** (spring), **RSS** (summer), **CoRL**, **IROS** (autumn) | films and talks, many free on the internet afterwards |
| **GTC** (NVIDIA), **SIGGRAPH** (graphics, simulation) | new tools, long technical talks |
| [NVIDIA robotics developer pages](https://developer.nvidia.com/isaac) and the release notes of Isaac Lab, Isaac Sim, Newton | what has changed in the tools you use |
| [LeRobot](https://github.com/huggingface/lerobot) | open data, small arms, helpful people |
| [ROS Discourse](https://discourse.openrobotics.org) | what robot builders talk about |

::: key Read release notes, not opinions
Ten people *talk* about a new version. One page *says* what has changed. Take twenty minutes for this one page and you know more than most who talk.
:::

### News: the five-question test

A film shows a humanoid that tidies up a flat. Before you are amazed or annoyed:

1. **Is it moving by itself** or is a person steering it? Is it written there?
2. **How often** did they film? Is there an uncut film?
3. **Is the place new** to the robot?
4. **How fast** truly?
5. **Can one buy it, download it or read about it**, or is there only the film?

Five times yes: be amazed, it is allowed! And then try to understand how it works.

## What stays when all tools change

Names of versions in this book will be old in two years. These things will not:

| Changes fast | Stays |
|---|---|
| which engine is the fastest | mass, force, friction, energy |
| the best network of the month | overfitting, honest tests, the simple rival |
| the names of tools | frames, transforms, time stamps |
| record numbers | "What happens if it breaks?" |
| which robot is famous | curiosity, patience, helping others |

If you have one evening, learn something from the left side. If you have one *year*, learn the right side.

## Bolt's last program

At the beginning of this book there was a sentence: a robot is a thing that **senses, thinks and acts**, again and again. Here is the whole book once more in twenty lines. Read it slowly. You know each line now.

```python
import numpy as np
rng = np.random.default_rng(77)
goal = np.array([2.0, 1.5])                                       # a red mug (chapter 6)
pos, speed = np.zeros(2), np.zeros(2)                             # the truth, which Bolt does not know
guess, doubt = np.zeros(2), 1.0                                   # what Bolt believes, and how unsure he is (24)
wall = np.array([1.0, .75]); dt = .1; battery = 100.0
for step in range(400):
    seen = pos + rng.normal(0, .08, 2)                            # sense, with noise (4, 10)
    guess, doubt = guess + speed * dt, doubt + .002               # guess on
    trust = doubt / (doubt + .08**2); guess += trust * (seen - guess); doubt *= 1 - trust      # and mix (24)
    pull = goal - guess                                           # think: where to? (15)
    away = guess - wall; near = np.linalg.norm(away)              # and what is in the way? (18)
    push = .9 * away / near**3 * (near < .7) + .5 * np.array([-away[1], away[0]]) / near**2 * (near < .7)
    want = 1.2 * pull / max(1, np.linalg.norm(pull)) + push - .4 * speed
    limit = .5 if near < .5 else .8                                # the safety layer has the last word (51)
    want *= min(1, limit / np.linalg.norm(want))
    speed += .35 * (want - speed); pos = pos + speed * dt; battery -= .05 + .3 * speed @ speed          # act (3, 14)
    if np.linalg.norm(goal - guess) < .06 and np.linalg.norm(speed) < .15: break
print(f"after {step * dt:.1f} s Bolt believes he is at {guess.round(2)}, truly he is at {pos.round(2)}")
print(f"distance to the mug {100 * np.linalg.norm(pos - goal):.0f} cm, battery {battery:.0f}%")
```
```out
after 6.9 s Bolt believes he is at [1.99 1.44], truly he is at [2.   1.45]
distance to the mug 5 cm, battery 91%
```

He does not know exactly where he is. Nobody does. But he looks, thinks, moves a little, and looks again.

## A letter

::: story To you, from Tara
*Hello,*

*when I began, I believed that robot people are very clever and never make mistakes. Now I know three of them. They make mistakes all day long. They only do it on purpose, one at a time, and they write it down.*

*Bolt is a bit older now. He has a new eye, one of his bottle caps is missing, and he still sometimes drives into the cupboard. I love him very much.*

*Grandfather asked what I want to build next. I said: something that helps grandmother to get up. He was quiet for a while and then he looked for his screwdriver.*

*What will you build?*

*Tara*

*P.S. Begin small. Begin today. Bolt says hello: beep.*
:::

::: try The last exercise
Take the first page of your notebook, or a new one. Write one sentence: "**I will build a robot that ...**" Under it: the number that decides, the simplest rival, and what you do tomorrow after breakfast. Then close the book.
:::

::: can
- I can name five open riddles and say why they are hard.
- I have three sieves for news and a fixed time for them.
- I can tell what changes fast and what stays.
- I know what I will build next.
:::

::: quiz
Q: A film of a robot has no information about steering. What do you assume?
A: That one doesn't know. Many impressive films are teleoperated. Look for a sentence or a paper about it.
Q: Why is the way from 95% to 99.99% so long?
A: The remaining failures are rare and all different. Each needs its own idea, and to prove such a number one needs tens of thousands of trials.
Q: You have a free year. Newest tool or old foundations?
A: Mostly foundations: forces, frames, chance, honest tests. With them you learn each new tool in days.
Q: What are the three words that describe each robot?
A: Sense, think, act. And then again.
:::
