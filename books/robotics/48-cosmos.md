# Cosmos: a machine that dreams the world
> Rain on Monday, snow on Tuesday, a cat on the road on Wednesday. All before breakfast, all without a camera.

::: story Eyes closed
"Close your eyes," says grandfather. "I push the glass over the edge of the table. What happens?"

"It falls. It breaks. The milk runs under the cupboard. Grandmother comes in and says: *Who was that?*"

"You have not seen any of it!"

"But I know it," says Tara.

She has a **world model** in her head: a machine that continues the film. It was trained by ten years of spilled milk.
:::

## What a world model does

It gets a beginning (a picture, a film, a sentence, an action) and continues: *what will probably happen next?*

| You give | You get | Good for |
|---|---|---|
| a sentence | a film | rare scenes nobody has filmed |
| a picture + "the arm goes left" | the next seconds | trying an action before doing it |
| a simulated film + "now at night, in the rain" | the same movements, another look | a hundred films out of one |
| a film + a question | an answer in words | "Could this really happen? Why did the cup fall?" |

## Build one: the smallest world model

A swing. State: angle and speed. Action: a push. We do **not** tell the computer any physics. It only sees examples "this was before, that was after" and learns to continue.

```python
import numpy as np
rng = np.random.default_rng(0)
dt = .05
def world(th, w, u):                                              # the truth; the learner never sees this line
    w = w + dt * (-9.81 * np.sin(th) - .1 * w + u); return th + dt * w, w
def eyes(th, w, u): return np.stack([np.sin(th), np.cos(th), w / 6, u / 4], -1)
A, B = rng.normal(0, 1, (4, 200)), rng.uniform(-3, 3, 200)
def bricks(x): return np.tanh(x @ A + B)                          # 200 random building bricks
def learn(n):
    th, w, u = rng.uniform(-np.pi, np.pi, n), rng.uniform(-9, 9, n), rng.uniform(-4, 4, n)
    H = bricks(eyes(th, w, u)); _, w2 = world(th, w, u)
    return np.linalg.solve(H.T @ H + 1e-6 * np.eye(200), H.T @ (w2 - w))
def dream(M, th, w, u):
    w = w + bricks(eyes(th, w, u)) @ M; return th + dt * w, w
models = {n: learn(n) for n in (12, 30, 1000)}
print("typical error of the dream in degrees after ...")
print("examples      1 step   10 steps   40 steps   100 steps")
for n, M in models.items():
    th, w = rng.uniform(-2, 2, 400), rng.uniform(-3, 3, 400); a, b = th.copy(), w.copy(); row = []
    for k in range(1, 101):
        u = rng.uniform(-4, 4, 400); th, w = world(th, w, u); a, b = dream(M, a, b, u)
        if k in (1, 10, 40, 100): row.append(np.degrees(np.median(np.abs(a - th))))
    print(f"{n:6d}    " + "   ".join(f"{e:8.2f}" for e in row))
```
```out
typical error of the dream in degrees after ...
examples      1 step   10 steps   40 steps   100 steps
    12        0.07       4.06      14.18      29.03
    30        0.05       2.59       1.89       6.06
  1000        0.00       0.02       0.04       0.10
```

The further you dream, the more goes wrong, because each step builds on the dream of the step before. More examples help a lot, but the error never becomes zero. **All world models have this disease**, the small one here and the giant one with 64 billion numbers. Short dreams are true, long dreams are fairy tales.

## Use the dream: try before you do

The push of our motor is too weak to lift the swing directly to the top. One must swing. Nobody tells the robot how. It dreams 200 different plans, keeps the best, varies them, dreams again, and then does **only the first step** of the best one. Then it looks at the real world and begins anew.

```python
def act(M, th, w, mean, rng, plans=200, ahead=35):
    spread = np.full(ahead, 3.0)
    for _ in range(3):
        U = np.clip(mean + spread * rng.normal(size=(plans, ahead)), -4, 4)
        a, b, score = np.full(plans, th), np.full(plans, w), np.zeros(plans)
        for k in range(ahead):
            a, b = dream(M, a, b, U[:, k]); b = np.clip(b, -15, 15)
            score += -np.cos(a) - .01 * b**2                      # high up is good, racing is bad
        best = U[np.argsort(-score)[:20]]; mean, spread = best.mean(0), best.std(0) + .1
    return mean
for n, M in models.items():
    good, first = 0, []
    for trial in range(3):
        r = np.random.default_rng(trial); th, w, plan, up = r.normal(0, .1), 0.0, np.zeros(35), []
        for k in range(130):
            plan = act(M, th, w, plan, r); th, w = world(th, w, plan[0]); plan = np.append(plan[1:], 0)
            up.append(np.cos(th) < -.9)
        good += np.mean(up[-40:]) > .9; first.append(np.argmax(up) * dt if any(up) else np.nan)
    print(f"learned from {n:4d} examples: stands at the top in {good} of 3 trials" + (f", first there after {np.nanmean(first):.1f} s" if np.isfinite(first).any() else ""))
```
```out
learned from   12 examples: stands at the top in 3 of 3 trials, first there after 3.5 s
learned from   30 examples: stands at the top in 3 of 3 trials, first there after 3.4 s
learned from 1000 examples: stands at the top in 3 of 3 trials, first there after 3.3 s
```

No reward was tried out in the real world, nothing was broken. Nobody ever showed it *how to swing up*. The examples were single moments, all mixed up. It found the whole movement only from knowing how the world continues. This is the reason why so many people work on world models.

And look closely: even the poor model with 12 examples does it, although its long dreams are nonsense (29° wrong after 100 steps). Why? The plan looks only 35 steps ahead, and after each single step the robot **looks at the real world again**. Short dreams plus open eyes beat long dreams. A swing is a simple world, of course. A kitchen needs millions of examples.

## Cosmos

**Cosmos** is NVIDIA's family of open world models for physical AI. It has grown through three generations:

| Time | Names |
|---|---|
| 2025 | *Predict* (continue a film), *Transfer* (change the look), *Reason* (understand and judge) as separate models |
| late 2025 | *Predict 2.5*: text, picture and film in one model |
| 2026 | **Cosmos 3**: one model with two towers, one that **reasons** and one that **generates**. Sizes *Nano* (16 billion) and *Super* (64 billion), a smaller *Edge* announced |

Details and downloads: [the paper](https://arxiv.org/abs/2606.02800), [github.com/nvidia/Cosmos](https://github.com/nvidia/Cosmos). For trying out there are finished containers:

```sh
docker run --gpus=all -e NGC_API_KEY=$NGC_API_KEY -e NIM_MODEL_SIZE=nano -p 8000:8000 \
  nvcr.io/nim/nvidia/cosmos3-reasoner:latest
```

Then you send it a film and ask: *"Did the gripper really hold the cup? Answer yes or no, and say why."*

## The favourite use: one film becomes a hundred

```flow
Isaac Sim | the arm takes a cup; exact labels: where is what, which pixel is what
Control pictures | edges, depth, segmentation of this film
Cosmos Transfer | "a rustic kitchen, evening light, scratched table"
A hundred looks | the movement is the same, so the labels are still right
Judge | throw away films with mistakes
Train | the policy sees a hundred kitchens
```

The trick is in the second line. The world model may paint, but it must keep the **edges and depth**. Therefore the cup stays where it is, and the labels from the simulator still fit.

## The judge

Dreams contain mistakes: six fingers, a cup that melts into the table, a door that opens backwards. If they go into training, the robot learns nonsense. So a second model judges each film. How much does it help?

```python
def after_judge(wrong, catches, loses):
    """wrong: share of bad films. catches: share of bad ones found. loses: share of good ones thrown away by mistake."""
    bad, good = wrong * (1 - catches), (1 - wrong) * (1 - loses)
    return bad / (bad + good), bad + good
print("bad films before   judge finds   bad films after   films left of 1,000")
for wrong, c, l in ((.25, 0, 0), (.25, .8, .1), (.25, .95, .3), (.05, .8, .1)):
    after, left = after_judge(wrong, c, l)
    print(f"{100 * wrong:12.0f}%   {100 * c:12.0f}%   {100 * after:14.1f}%   {1000 * left:14.0f}")
```
```out
bad films before   judge finds   bad films after   films left of 1,000
          25%              0%             25.0%             1000
          25%             80%              6.9%              725
          25%             95%              2.3%              537
           5%             80%              1.2%              865
```

A strict judge throws away good films, too. That is cheap: dream some more. Letting a bad film through is expensive.

## Simulator or world model?

| | Simulator (Isaac Sim) | World model (Cosmos) |
|---|---|---|
| Knows | the laws you gave it | what it saw in millions of films |
| Exact | yes: positions, forces, labels | no: "looks right" |
| New scene | somebody must build it | one sentence |
| Cloth, water, smoke, crowds | hard work | easy |
| Same input, same result | yes | usually not |
| Can be wrong without a sign | seldom | **often** |

They are not rivals. The simulator is the skeleton, the world model is the skin.

::: warn Beautiful is not true
A film can look perfect and break physics: a ball rolls uphill a little, a mass changes. Your eye does not notice. Never *measure* anything in a dreamed film, never prove safety with it, and always test the trained robot with real or simulated physics.
:::

::: nv The kitchen for data
A whole recipe, the *Physical AI Data Factory Blueprint* (since March 2026), joins the parts: **Cosmos Curator** cuts, sorts and describes huge amounts of film; Cosmos multiplies them; **Cosmos Evaluator** judges; **OSMO** (next chapter) runs it all on many computers.
:::

::: try The dream game
One child describes a scene and stops: "A boy runs with an ice cream over wet tiles …" Everybody writes the next three seconds and then the next *minute*. Compare. The three seconds are nearly the same on all papers. The minutes are all different. That is the table with 1 step and 100 steps.
:::

::: job
**"Would you train a robot only in a world model?"** Say what it is good for: variety of looks, rare events, cheap first training, choosing between plans over a short time. Say where it breaks: contact and force, long times, no guarantee. Then the mixture: real data for truth, simulation for exact labels and contact, dreams for variety, a judge in between, and a final test in the real world.
:::

::: can
- I can explain a world model with a falling glass.
- I can explain why dreams get worse with time.
- I can explain "dream many plans, do one step, look again".
- I can say why edges and depth are kept when the look is changed.
:::

::: quiz
Q: Why does the error of a world model grow with each step?
A: Each new picture is built on the one that was dreamed before. Small mistakes are carried on and grow.
Q: Why does the robot do only the first step of its best plan?
A: After it the real world is looked at again, so the errors of the dream cannot add up.
Q: You change a simulated film to "night, rain". Why are the labels still right?
A: The model is forced to keep edges and depth, so every thing stays in the same place.
Q: What can a simulator promise that a world model cannot?
A: Fixed laws: the same input gives the same result, with exact positions and forces.
:::
