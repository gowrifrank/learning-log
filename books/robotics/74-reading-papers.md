# How to read a research paper
> Eight pages of small letters. You need ten minutes to know if you need an hour.

::: story The recipe from the famous cook
Grandmother has a recipe from a famous cook. "Best cake in the world!" it says. Tara reads: *Take good flour, bake until ready.*

"How much flour? How hot? Best compared with *which* cakes? Who tasted?"

Grandmother laughs. "Now you read like a scientist. The cook writes what he is proud of. You must look for what he forgot to say."
:::

## Three passes

Do not read a paper like a novel. Read it like a map: first from high above, then lower.

| Pass | Time | Read | Then you know |
|---|---|---|---|
| **1. Fly over it** | 5 to 10 min | title, summary, all pictures with their text, the biggest table, the end | what is claimed, and if it matters to you |
| **2. Walk through it** | 1 hour | everything except proofs; mark each unknown word | how it works and how it was tested |
| **3. Live in it** | days | each line; build it again, small | what they did not write |

Of twenty papers, twenty get pass 1, about four get pass 2, and perhaps one gets pass 3. This is not laziness. It is the craft.

## Eight questions with a pencil

Write the answers on *one* page. If you can't fill one in, that is information too.

1. What can one do now that one could not do before? *(one sentence, no foreign words)*
2. Why did it not work before?
3. What is the **one** new idea? (There is almost always only one.)
4. What goes in, what comes out? With numbers: how many pictures, which rate, how many joints.
5. What is it compared with, and did the rival get the same care?
6. How many trials, how many seeds, how many robots, how many different places?
7. When does it fail? Do they say it themselves?
8. Could I repeat it? Is there code, data, a list of settings?

## The drawing trick

Close the paper. Draw the method from memory as boxes and arrows, and write on each arrow *what* flows and *how big* it is. Where your pencil stops, you have not understood it. Open the paper only for this place. This trick saves more time than any other.

## How numbers can fool you, without any lie

Nobody has to cheat. It is enough to try many things and show the best one. Here all twenty versions are **equally good**: exactly 70%.

```python
import numpy as np
rng = np.random.default_rng(0)
true, versions = .70, 20
print("trials each   the best of 20 shows   tested again   how often it 'beats' an old 70% by 10 points or more")
for trials in (10, 20, 50, 200, 1000):
    first = rng.binomial(trials, true, (20_000, versions)) / trials
    best = first.max(1); again = rng.binomial(trials, true, 20_000) / trials
    print(f"{trials:8d} {100 * best.mean():18.0f}% {100 * again.mean():17.0f}% {100 * np.mean(best >= .80 - 1e-9):22.0f}%")
```
```out
trials each   the best of 20 shows   tested again   how often it 'beats' an old 70% by 10 points or more
      10                 94%                70%                    100%
      20                 88%                70%                    100%
      50                 82%                70%                     81%
     200                 76%                70%                      2%
    1000                 73%                70%                      0%
```

With ten trials each, the best of twenty *equal* versions shows 94%. Somebody could write in good faith: "Our version 13 improves success from 70 to 94%." Tested again, it has 70%. Even with 50 trials each, the "gain" of ten points appears in four of five such searches. Only with 200 trials and more the ghost disappears.

This effect has a name: **the winner's curse**. The winner of many tries was good *and lucky*. When it is tested again, the luck is gone.

::: key What to do against it
Choose with one set of trials, report with **another, fresh** one. Look in a paper for the sentence "we selected the best ... on validation and report on test". If it is not there, subtract something in your head.
:::

## A field guide to big sentences

| It says ... | Ask ... |
|---|---|
| "zero-shot" | Zero examples of *what*? This object, this room, this robot? |
| "generalises to unseen objects" | How different? Another mug is not another world. |
| "in the real world" | How many places, how many days, how many persons who reset it? |
| "real time" | On which computer? Camera delay included? |
| "outperforms by 40%" | 40 points (50 → 90) or 40 per cent (10 → 14)? |
| "autonomous" | Who stood beside it, and how often did they help? |
| the film runs "4×" | How long does it take truly? |
| "state of the art" | On which test, of which year, chosen by whom? |

This is not meant to be mean. Most authors are careful and proud. A good paper answers these questions itself, and you will soon love those papers.

## Build it small

Pass 3 is reproducing. Not the whole thing! Make the **smallest version that could show the idea**.

```flow
One claim | the most important sentence
Smallest world | 2 joints instead of 29, 100 pictures instead of a million
Simple rival first | so that you know the test works
Their idea | with their numbers
Take the idea out again | does the gain disappear?
Write one page | what I saw, also if it did not work
```

The fifth box is called **ablation**. If the gain stays when the idea is gone, then the idea was not the reason.

This book did this many times: the world model in chapter 48 with a swing, flow matching in chapter 33 with a few points. The ideas behind huge systems often fit into forty lines.

## Sixteen papers that carry the field

Titles, so that you can find them; nearly all are free on [arxiv.org](https://arxiv.org). Old ones are not worse: they are the roots.

| Topic | Paper | Read it because |
|---|---|---|
| Estimation | *A New Approach to Linear Filtering and Prediction Problems* (Kalman, 1960) | the root of all state estimation |
| Planning | *Rapidly-exploring Random Trees* (LaValle, 1998) | four pages, one lovely idea |
| Contact | *Impedance Control: An Approach to Manipulation* (Hogan, 1985) | how to touch the world |
| Learning by trying | *Proximal Policy Optimization Algorithms* (Schulman and others, 2017) | behind most walking robots |
| Sim to real | *Domain Randomization for Transferring Deep Neural Networks ...* (Tobin and others, 2017) | reality as one more variant |
| Dogs | *Learning quadrupedal locomotion over challenging terrain* (Lee and others, 2020) | teacher and student |
| Many robots at once | *Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning* (Rudin and others, 2021) | why GPUs changed everything |
| Hands | *Solving Rubik's Cube with a Robot Hand* (OpenAI, 2019) | bold, with clear limits |
| Attention | *Attention Is All You Need* (Vaswani and others, 2017) | the transformer |
| Copying | *Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware* (Zhao and others, 2023) | chunks of actions, cheap arms |
| Copying | *Diffusion Policy* (Chi and others, 2023) | choose a way, do not average |
| Words to actions | *RT-2: Vision-Language-Action Models ...* (Brohan and others, 2023) | the beginning of VLA models |
| Open robot model | *GR00T N1: An Open Foundation Model for Generalist Humanoid Robots* (NVIDIA, 2025) | two systems, fast and slow |
| Pictures to 3D | *NeRF* (Mildenhall and others, 2020), then *3D Gaussian Splatting* (Kerbl and others, 2023) | how a scan becomes a scene |
| Rewards by AI | *Eureka: Human-Level Reward Design via Coding Large Language Models* (Ma and others, 2023) | an AI writes the reward, simulation judges |

Start with the one whose robot you like best. One paper per week is fifty per year; hardly anybody does this, and you hear it in the first five minutes of a talk.

::: tip Ask an AI, but the right way round
Not: "Summarise this paper." Then *it* has read, and you have not. Better: read pass 1, draw your boxes, and ask: "Here is my explanation. Where is it wrong?" or "Explain only equation 4, with numbers." And check answers in the paper itself, because an AI may invent details that sound right.
:::

::: warn First on arXiv does not mean checked
On arXiv everybody can publish after a light look by the site. Papers from conferences such as RSS, CoRL, ICRA or NeurIPS were read by other scientists. This does not make them true, and new arXiv papers may be excellent. But it is good to know which kind you hold in your hands.
:::

::: try One page tonight
Choose a paper from the table. Ten minutes, pass 1 only. Then write three sentences: *They can now ... Before, this did not work because ... I do not believe yet that ...* The third sentence is the most important one.
:::

::: nv
Many papers from NVIDIA's robotics research come with code and with an environment for Isaac Lab, so that you can start pass 3 on the same day. Look on the project page for "code", check which version of Isaac Lab it needs, and first run *their* example unchanged. Only then change something.
:::

::: job
**"Which paper impressed you lately?"** Everybody can name a famous one. Say: *the one idea*, *the number*, *what I doubt*, and best of all *"I built a small version, and here is what happened"*. A well-founded doubt shows more than ten compliments.
:::

::: can
- I can decide in ten minutes if a paper is worth an hour.
- I can answer the eight questions on one page.
- I can explain the winner's curse with twenty equal versions.
- I can plan a small reproduction with an ablation.
:::

::: quiz
Q: Twenty settings were tried with ten trials each, the best one has 100%. What do you expect in a second test?
A: Clearly less. It was chosen because it was lucky. Test the winner again with fresh trials.
Q: "Our method improves success by 50%." What do you ask?
A: From where to where? From 10% to 15% is also "50% better".
Q: What is an ablation?
A: One takes a part out and looks if the gain disappears. So one learns which part does the work.
Q: Why should you draw the method with the paper closed?
A: Reading feels like understanding. Only the empty sheet shows the gaps.
:::
