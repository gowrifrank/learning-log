# cuRobo and cuMotion: a thousand plans in one blink
> Do not search for one good way. Start a hundred ways at once and keep the best.

::: story The way to school
"Which way to school is the quickest?" asks Tara.

She could walk one way each day and compare after a month. Instead she asks her whole class. Thirty children leave the same crossing at the same second, each takes another way, and all shout when they arrive.

After eight minutes she knows the answer. Not because anybody was clever. Because **thirty were walking at the same time**.
:::

That is the whole idea of this chapter. In chapter 13 you met planners that search, step by step. Here comes the GPU way.

## Two names, one family

| Name | What it is |
|---|---|
| **cuRobo** | an open library (Apache 2.0) from NVIDIA's research laboratories: movement kinematics, inverse kinematics, collision, planning, optimising, all on the GPU, built on PyTorch and Warp |
| **cuMotion** | the same kind of planning as a product part: a plug-in for *MoveIt* in Isaac ROS (chapter 45) and inside Isaac Sim |

Numbers as reported by the project (version 0.9, November 2026): for a seven-joint arm, 2,590 test problems, 99.7% solved, **3.8 milliseconds** on average on a strong desktop card and about 26 ms on a Jetson AGX Orin. A blink of your eye takes 150 ms.

## Trick 1: everything is a ball

The question "does the arm touch something?" is asked millions of times. With the true 3D shape it is slow. So the robot is wrapped in balls:

```svg
<svg viewBox="0 0 640 170" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#76b900" stroke-width="2"><circle cx="90" cy="120" r="26"/><circle cx="128" cy="92" r="24"/><circle cx="166" cy="66" r="23"/><circle cx="206" cy="48" r="24"/><circle cx="252" cy="56" r="21"/><circle cx="292" cy="70" r="20"/><circle cx="330" cy="86" r="20"/><circle cx="366" cy="104" r="15"/></g><path d="M90 120 L206 48 L330 86 L372 108" fill="none" stroke="#8fd3ff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><rect x="430" y="60" width="150" height="80" rx="4" fill="#3a2a12" stroke="#ffb347" stroke-width="2"/><text x="505" y="106" fill="#ffb347" font-size="15" text-anchor="middle">shelf</text><path d="M381 104 L430 104" stroke="#ff6b6b" stroke-width="2" stroke-dasharray="4 3"/><text x="405" y="96" fill="#ff6b6b" font-size="13" text-anchor="middle">d</text><text x="200" y="160" fill="#9fb09a" font-size="14" text-anchor="middle">arm (blue) wrapped in balls (green)</text></svg>
```

For a ball the question is one line: **distance from the middle to the obstacle, minus the radius.** Negative means a crash. And one line can be calculated for all balls, all positions and all plans together.

```python
import numpy as np
L = np.array([.5, .4, .3])                                       # a flat arm with three links, in metres
def balls(q, per=5):
    """q: (..., 3) joint angles -> middle points of all balls (..., 15, 2)."""
    a = np.cumsum(q, -1); step = np.stack([np.cos(a), np.sin(a)], -1) * L[:, None]
    base = np.concatenate([np.zeros_like(step[..., :1, :]), np.cumsum(step, -2)[..., :-1, :]], -2)
    f = (np.arange(1, per + 1) / per)[:, None]
    return (base[..., None, :] + f * step[..., None, :]).reshape(*q.shape[:-1], -1, 2)
def gap(q, obstacles, r=.05):
    """Smallest free space between the balls and round obstacles (x, y, radius). Negative = crash."""
    p = balls(q)[..., None, :]
    return (np.linalg.norm(p - obstacles[:, :2], axis=-1) - obstacles[:, 2] - r).min((-1, -2))
vase = np.array([[.55, .45, .12]])
rng = np.random.default_rng(0)
many = rng.uniform(-np.pi, np.pi, (50_000, 3))
free = gap(many, vase) > 0
print(f"{many.shape[0]:,} arm poses x 15 balls = {many.shape[0] * 15:,} distances in one line of code")
print(f"{100 * free.mean():.0f}% of all random poses do not touch the vase")
```
```out
50,000 arm poses x 15 balls = 750,000 distances in one line of code
93% of all random poses do not touch the vase
```

On your processor this takes a moment. On a GPU it is nothing. For a real robot the balls are described once in a file. cuRobo has a program that puts them into the shape for you.

::: warn The balls are your truth
If a ball is missing at the elbow, the planner believes that the elbow is air. If the balls are too large, the robot refuses to go near the table. **Look at the picture of the balls before the first real movement.** Many mysterious crashes and refusals live here.
:::

## Trick 2: bend the whole way at once

A way is a row of 30 arm poses. Give each way a grade: **bad when it touches, bad when it jerks**. Then bend all 30 poses a bit in the direction that makes the grade better. Repeat 100 times. This is **trajectory optimisation** (chapter 14), like pulling a rubber band around a vase.

It has one disease. If the band starts on the wrong side of the vase, it gets stuck there.

## Trick 3: many starts

So begin with many different bands: straight, bent left, bent right, wildly bent. All are optimised **at the same time**, and the best one without a crash wins.

```python
N = 24                                                            # poses in one way
D = np.diff(np.eye(N + 2), 2, axis=0)[:, 1:-1]                    # measures how much a way bends
smooth = np.linalg.inv(D.T @ D + 1e-3 * np.eye(N)); smooth /= smooth.max()
def plan(start, goal, obstacles, seeds, rng, rounds=80):
    t = np.linspace(0, 1, N + 2)[1:-1, None]
    way = start + t * (goal - start) + np.sin(np.pi * t) * rng.normal(0, 1.2, (seeds, 1, 3)) * (np.arange(seeds) > 0)[:, None, None]
    for _ in range(rounds):
        p = balls(way); d = p[..., None, :] - obstacles[:, :2]; r = np.linalg.norm(d, axis=-1)
        push = np.maximum(0, .05 + .04 + obstacles[:, 2] - r)     # how deep a ball is inside (with 4 cm of reserve)
        f = (push[..., None] * d / r[..., None]).sum(-2)          # push it out
        a = np.concatenate([np.zeros_like(p[..., :1, :]), p[..., 4:-1:5, :]], -2)   # where the three joints are
        grad = np.zeros_like(way)
        for j in range(3):                                        # turn "push the ball" into "turn joint j"
            arm = p[..., 5 * j:, :] - a[..., j:j + 1, :]
            grad[..., j] = (arm[..., 0] * f[..., 5 * j:, 1] - arm[..., 1] * f[..., 5 * j:, 0]).sum(-1)
        way = way + 6 * np.einsum("ij,sjk->sik", smooth, grad)
    whole = np.concatenate([np.broadcast_to(start, (seeds, 1, 3)), way, np.broadcast_to(goal, (seeds, 1, 3))], 1)
    fine = np.concatenate([whole[:, :-1] + k / 4 * np.diff(whole, axis=1) for k in range(4)], 1)
    ok = gap(fine, obstacles).min(1) > 0                          # check in between the poses, too!
    length = np.linalg.norm(np.diff(whole, axis=1), axis=-1).sum(1)
    return (length[ok].min() if ok.any() else None)
problems = []
while len(problems) < 60:
    obs = np.column_stack([rng.uniform(-.9, .9, (4, 2)), rng.uniform(.06, .14, 4)])
    s, g = rng.uniform(-2.5, 2.5, (2, 3))
    if np.linalg.norm(obs[:, :2], axis=1).min() > .3 and min(gap(s, obs), gap(g, obs)) > .02: problems.append((s, g, obs))
print("starts   solved   average length of the way (on the problems that all can solve)")
result = {k: [plan(s, g, o, k, np.random.default_rng(1)) for s, g, o in problems] for k in (1, 4, 16, 64)}
common = [i for i in range(60) if all(result[k][i] is not None for k in result)]
for k, r in result.items():
    print(f"{k:5d}   {100 * sum(x is not None for x in r) / 60:5.0f}%   {np.mean([r[i] for i in common]):6.2f} rad")
```
```out
starts   solved   average length of the way (on the problems that all can solve)
    1      63%     2.81 rad
    4      75%     2.80 rad
   16      77%     2.79 rad
   64      87%     2.78 rad
```

Look at the column "solved". One start finds a way in 63 of 100 cases, 64 starts in 87, and their ways are a tiny bit shorter, too. On a processor 64 starts cost much more than one. On a GPU they cost almost the same as one. **That is why the GPU changes the method, not only the speed.**

And notice the line with *"in between the poses"*. A way that is free at 24 points can still go through a thin pole between point 7 and 8. Real libraries call the cure *swept* or *continuous* collision checking.

## The complete recipe of cuRobo

```flow
Goal of the hand | "gripper here, turned like this"
Inverse kinematics | hundreds of arm poses that reach it, all at once
Starts | straight ones, bent ones, and some from a quick graph search
Optimise | hundreds of ways: no crash, within limits of speed, acceleration, jerk
Make it quick | shorten the time until a limit is reached
Check and choose | the best valid way, finely sampled, for the controller
```

## Try it

*(As of version 0.9; [read the live guide](https://nvlabs.github.io/curobo/latest/). It needs an NVIDIA card with 4 GB or more on Linux.)*

```sh
git clone https://github.com/NVlabs/curobo && cd curobo
uv venv --python 3.11 && source .venv/bin/activate
uv pip install .[cu13-torch]
python -c "import curobo; print(curobo.__version__)"
python -m curobo.examples.getting_started.motion_planning --visualize
```

The example loads a robot file (`franka.yml`) and a world file (`collision_test.yml`), warms up, plans, and shows the way in your browser. The first call is slow, because GPU programs are compiled. That is what the *warm-up* is for: do it once at the start and **never in the middle of a movement**.

For your own robot you need its URDF:

```sh
python -m curobo.examples.getting_started.build_robot_model --urdf my_robot.urdf --asset-path meshes/ --output my_robot.yml
```

::: warn The version trap
Version 0.8 (spring 2026) was a rewrite. Examples on the internet for versions 0.7 and older use other names. Look at the date of every example before you copy it.
:::

## Where do the obstacles come from?

- **Known world:** you write down table, shelf and box as simple blocks.
- **Seen world:** a depth camera feeds a 3D map (*nvblox*, next chapter), and the planner reads the distances from it.

One more detail from the seen world: the camera also sees *the robot itself*. The arm must be cut out of the picture, or the planner believes that it is already inside an obstacle and refuses to move at all.

## When to use what

| Situation | Choose |
|---|---|
| The same movement all day | teach it once, no planner |
| New goals, changing obstacles | cuRobo / cuMotion |
| Very narrow, like a labyrinth | search planners such as RRT (chapter 13); cuRobo contains a GPU version, too |
| Touching, pushing, inserting | force control (chapter 16) or a learned policy |
| Reacting 100 times a second | a fast local controller (MPC, chapter 18), also on the GPU |

::: job
**"Our planner fails in 1 of 200 cases. What do you do?"** First *collect* the 1s: save start, goal and world of each failure. Then sort them: goal not reachable? start already in collision (balls too large, the robot sees itself)? truly narrow? Each has a different cure: check the goal earlier, repair the balls or the mask, more starts or a search planner. And define what the robot does when no way is found: stay, tell, ask. "No plan" must be a normal answer, not an error at midnight.
:::

::: can
- I can explain why robots are wrapped in balls.
- I can explain trajectory optimisation with a rubber band.
- I can explain why many starts help and why the GPU makes them nearly free.
- I can name two mistakes that make a planner refuse to move.
:::

::: quiz
Q: The distance from a ball's middle to the wall is 12 cm, its radius is 15 cm. What does it mean?
A: 12 − 15 = −3. The ball is 3 cm inside the wall: a crash.
Q: Why does one optimised way sometimes fail although a free way exists?
A: It started on the wrong side of an obstacle and got stuck there. Other starts find the other side.
Q: Why is the first plan after the program's start so slow?
A: The GPU programs are compiled at first use. Therefore one warms up before the robot begins to work.
Q: The arm does not move and reports "start in collision", although nothing is near. Name two causes.
A: The balls of the robot are too large, or the depth camera sees the arm itself as an obstacle.
:::
