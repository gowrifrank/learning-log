# Robot foundation models: one brain for many jobs
> Eyes that know the world, ears that understand a sentence, hands that act. All in one network.

::: story The new helper in the kitchen
Two helpers start on Monday. The first has never seen a kitchen. You have to show each movement a hundred times.

The second has never worked in *your* kitchen, but has watched ten thousand cooking films and has read every cookbook. You say: "Please bring me the thing for the soup." The helper looks around and brings the ladle.

The first helper is a policy trained from zero. The second is a **foundation model**.
:::

## What is a foundation model?

A large network that has first learned **general** things from enormous data (pretraining) and is then trained a little for **your** task (fine-tuning). Language models read the internet. Robot models watch videos of people, recordings of many robots, and simulations.

## VLA: vision, language, action

```flow
See | camera pictures, cut into tokens
Hear | "put the red cup on the shelf"
Feel | joint angles, gripper
Think | a large vision-language network
Act | an action head draws the next chunk of movement
~ 5 to 50 times per second
```

Two parts work together, and they are often compared with two ways of thinking:

| | Slow thinker | Fast doer |
|---|---|---|
| What | vision-language model, billions of weights | action network (diffusion or flow matching) |
| Question | "What is meant? Where is it?" | "Which movement now?" |
| Speed | a few times per second | every 10 to 50 ms, with chunks |

::: key
A VLA does not get its knowledge about cups from robot data. It gets it from pictures and texts of the whole world. Robot data only teaches it how to *move*.
:::

## The pieces of the action head

In chapter 32 you met diffusion: from noise to movement. Most VLAs do this with **flow matching**. The training is wonderfully simple:

1. Take a real movement *a* and random noise *n*.
2. Mix them: `x = (1 − t)·n + t·a`, with a random t between 0 and 1.
3. The network sees x, t and the picture, and must say the arrow from noise to movement: `a − n`.

When it runs: start at noise, follow the arrows for a few steps (4 to 10), done.

```python
import numpy as np
rng = np.random.default_rng(1)
# The movement depends on the "sentence": 0 = "go left", 1 = "go right". We learn arrows from examples.
N = 20000
said = rng.integers(0, 2, N)
a = np.where(said == 0, -1.0, 1.0) + rng.normal(0, .05, N)     # demonstrations
n, t = rng.normal(0, 1, N), rng.uniform(0, 1, N)
x, arrow = (1 - t) * n + t * a, a - n

def features(x, t, s):                                          # a small table of bumps instead of a big network
    bx, bt = np.linspace(-3, 3, 25), np.linspace(0, 1, 9)
    fx = np.exp(-((x[:, None] - bx) / .25)**2); ft = np.exp(-((t[:, None] - bt) / .12)**2)
    f = (fx[:, :, None] * ft[:, None, :]).reshape(len(x), -1)
    return np.concatenate([f * (s == 0)[:, None], f * (s == 1)[:, None]], 1)
F = features(x, t, said)
W = np.linalg.solve(F.T @ F + 1e-2 * np.eye(F.shape[1]), F.T @ arrow)

for word, s in (("go left", 0), ("go right", 1)):
    z = rng.normal(0, 1, 500)                                    # noise
    for k in range(10): z = z + 0.1 * features(z, np.full(500, k / 10), np.full(500, s)) @ W
    print(f"'{word}': average movement {z.mean():+.2f}, right side in {np.mean((z > 0) == s) * 100:.0f}% of tries")
```
```out
'go left': average movement -1.00, right side in 100% of tries
'go right': average movement +1.00, right side in 100% of tries
```

Your first language-steered flow policy. The big ones are the same with pictures, sentences and 30 joints.

## World models: dreaming before doing

A **world model** predicts what happens next: *"if I push the glass here, it falls"*. It can be used in four ways:

- **Imagine training data**: one real video becomes a hundred, in rain, at night, with other tables.
- **Test**: try the policy in the dream before it touches the real world.
- **Plan**: dream several actions, choose the best (chapter 16: MPC, now with pictures).
- **Act**: a model that can predict the video of a task also knows most of what is needed to do it. These are called **world-action models**: video and action are predicted together.

| Model kind | Input → output |
|---|---|
| Vision-language model (VLM) | pictures + text → text |
| VLA | pictures + text + state → actions |
| World model | pictures + actions → future pictures |
| World-action model (WAM) | pictures + text + state → future pictures **and** actions |

::: warn A dream is not physics
A video model can draw a beautiful picture in which a cup passes through a table. Physics engines are strict and look plain; world models look wonderful and are not strict. Good teams use **both**, and check the dream with rules or a second model.
:::

## The pyramid of data

```layers
Real robot data | little, expensive, exactly right (hundreds to thousands of hours)
Synthetic data | simulation and world models: as much as you can compute
Human video | first-person recordings of everyday work: huge, but without joint angles
Internet | pictures, films, text: endless, general knowledge
```

The further down, the more there is, and the less it fits your robot. The art is to use all layers: general knowledge from below, exactness from the top.

## Different bodies, one brain

A robot with 7 joints and one with 29 cannot share the same output list. Three tricks: a small **adapter** for each body before and after the shared brain; padding all actions to the same length; and describing movements **relative to the hand** ("2 cm forward") instead of by joint angles. This is called **cross-embodiment** learning.

## Fine-tuning in practice

1. Run the model **as it is** with an example from its own guide. If this fails, your data is not the problem.
2. Record 50 to 200 demonstrations in the format the model wants. Check three by eye and replay one **on the robot**.
3. Say exactly which numbers mean what: joint order, units, absolute or relative, gripper open = 0 or 1.
4. Fine-tune; first only the action part, then more if needed.
5. **Open-loop test**: feed recorded pictures, compare the predicted actions with the recorded ones.
6. **Closed-loop test**: in simulation, then slowly on the robot, 20 to 50 tries on fixed scenes.

Most failures live in step 3.

::: nv
**Isaac GR00T** is NVIDIA's open family of robot foundation models (VLA, and since late 2026 a world-action model), and **Cosmos** is its family of world models. They have chapters of their own: 47 and 48.
:::

::: job
**"VLA or classic pipeline (detect, plan, grasp)?"** Classic: precise, explainable, quick to certify; good for known parts and tight tolerances. VLA: flexible, understands language, handles soft and unknown things; but slower, hard to explain, needs data and careful tests. Often the best answer: **the VLA decides and moves roughly, classic control keeps the limits and does the last millimetre.**
:::

::: can
- I can explain a foundation model with the two kitchen helpers.
- I can draw a VLA with five boxes.
- I can explain flow matching in three steps.
- I can name four uses of a world model, and its greatest danger.
:::

::: quiz
Q: Where does a VLA learn what a "ladle" is?
A: Mostly from the pictures and texts its vision-language part was pretrained with.
Q: What does the network learn to predict in flow matching?
A: The arrow (velocity) that leads from noise to a real action.
Q: Why use actions relative to the hand?
A: They mean the same for robots with different bodies and starting points.
Q: Open-loop test good, closed-loop test bad. What can be the reason?
A: Small mistakes grow, delays, other camera pictures, wrong units or wrong joint order when executing.
Q: What is a world-action model?
A: A model that predicts future pictures and the actions together.
:::
