# The factory behind the robot: Capture, OSMO, Arena
> A single clever experiment makes a video. A factory of experiments makes a robot.

::: story The jam
Making one glass of strawberry jam is fun. Making a hundred is work: washing, cutting, cooking, filling, writing labels. Grandmother cuts while the first pot cooks. When the gas goes out, she does not begin again with the washing.

"You need a plan," says grandmother. "What waits for what? Who can work at the same time? And what do we do when something breaks?"

She has just described a *workflow orchestrator*.
:::

This chapter is about three helpers for the loop of chapter 36: **collect → run → test**.

## 1. Isaac Capture: recording demonstrations

[Isaac Capture](https://github.com/NVIDIA/IsaacCapture) (it now contains the older *Isaac Teleop*) records what people show to robots.

```flow
Device | headset, glove, small leader arm, 3D mouse
Retargeter | from your hand to the robot's hand (chapter 64)
Robot or simulator | does it
Recorder | cameras, joints, commands, with one common clock
Converter | into the format for training, for example LeRobot
```

The most underestimated word is **clock**. If the picture is 80 ms older than the joint angles, the policy learns to act too late. Clap once in front of the camera with the gripper at the start of a recording, and look later whether picture and motor current show the clap in the same moment. Film people do this, too.

## 2. OSMO: the conductor

A robot experiment has many steps on different computers: simulation on RTX cards, training on big GPUs, testing on a Jetson. [OSMO](https://github.com/NVIDIA/OSMO) is an open program that reads **one text file** with all steps and starts them in the right order on the right machine.

What is the art in it? Let us build a tiny one:

```python
import heapq
jobs = {  # name: (hours, needs, waits for)
    "make scenes":   (1, "cpu", []),
    "simulate A":    (4, "rtx", ["make scenes"]),
    "simulate B":    (4, "rtx", ["make scenes"]),
    "simulate C":    (4, "rtx", ["make scenes"]),
    "dream looks":   (3, "big", ["simulate A"]),
    "train":         (8, "big", ["simulate B", "simulate C", "dream looks"]),
    "test in sim":   (2, "rtx", ["train"]),
    "test on robot": (1, "jetson", ["train"]),
    "report":        (1, "cpu", ["test in sim", "test on robot"])}
def run(jobs, machines):
    free, done, running, now, log = dict(machines), {}, [], 0, []
    while len(done) < len(jobs):
        for name, (hours, need, waits) in jobs.items():
            if name not in done and all(name != r[1] for r in running) and all(w in done for w in waits) and free[need] > 0:
                free[need] -= 1; heapq.heappush(running, (now + hours, name)); log.append((now, name))
        now, name = heapq.heappop(running); done[name] = now; free[jobs[name][1]] += 1
    return now, log
one_after_other = sum(h for h, *_ in jobs.values())
print(f"one after the other: {one_after_other} hours")
for rtx in (1, 2, 3, 6):
    print(f"with {rtx} RTX machine{'s' if rtx > 1 else ' '}: {run(jobs, {'cpu': 2, 'rtx': rtx, 'big': 1, 'jetson': 1})[0]} hours")
longest = {}
for n in jobs: longest[n] = jobs[n][0] + max([longest[w] for w in jobs[n][2]], default=0)
print(f"the longest chain takes {max(longest.values())} hours. No number of machines can beat it.")
```
```out
one after the other: 28 hours
with 1 RTX machine : 24 hours
with 2 RTX machines: 20 hours
with 3 RTX machines: 19 hours
with 6 RTX machines: 19 hours
the longest chain takes 19 hours. No number of machines can beat it.
```

The last line is the important one. It is called the **critical path**. If you want to be faster, shorten a job *on this path*. Everything else is wasted money.

A workflow in a real system looks like a text of this kind (the idea, not the exact words; the [cookbook](https://github.com/NVIDIA/OSMO) has true examples):

```yaml
workflow:
  name: cup-to-tray
  tasks:
    - name: simulate
      image: my-registry/isaac-sim-scenes:1.4      # a frozen container: the same in a year
      command: [python, make_data.py, --episodes, "2000"]
      resources: {gpu: 1, platform: rtx}
    - name: train
      image: my-registry/policy:2.1
      command: [python, train.py, --data, "{{input:0}}"]
      inputs: [{task: simulate}]
      resources: {gpu: 8, platform: dgx}
```

Three habits separate a factory from a mess:

- **Containers with a fixed version.** "Latest" is a different thing each week.
- **Checkpoints.** Cheap cloud computers can be taken away at any second. A training that saves every ten minutes loses ten minutes.
- **A family tree for data.** From each trained policy you can go back: which data, which code, which settings.

## 3. Arena: the exam

[Isaac Lab-Arena](https://github.com/isaac-sim/IsaacLab-Arena) builds test worlds from bricks:

```formula
test = scene (kitchen) + robot body (which arm?) + task (cup on the tray)
```

Mix them, vary light, places and things, let thousands of tries run side by side on the GPU, and get a table. *(It is young: version 0.4, "alpha", in December 2026.)*

```sh
uv sync --locked
python isaaclab_arena/evaluation/experiment_runner.py runs.smoke_test.environment.type=cube_goal_pose \
  runs.smoke_test.policy.type=zero_action runs.smoke_test.rollout_limit.num_steps=20
```

This small command does something clever: it tests a policy that **does nothing**. If your exam gives good marks to a policy that does nothing, the exam is broken.

## Reading an exam like an expert

"The policy has 83%." A beginner is happy or sad. An expert asks: *where are the other 17%?*

```python
import numpy as np
rng = np.random.default_rng(3)
n = 3000
light = rng.choice(["day", "lamp", "dark"], n); thing = rng.choice(["mug", "glass", "bowl"], n); side = rng.choice(["left", "right"], n)
chance = np.full(n, .93)
chance[thing == "glass"] -= .08
chance[(thing == "glass") & (light == "dark")] -= .55              # the hidden weakness
chance[side == "left"] -= .02
ok = rng.random(n) < chance
print(f"all together: {100 * ok.mean():.0f}%")
for name, col in (("light", light), ("thing", thing), ("side", side)):
    print(f"  by {name:6s}" + "   ".join(f"{v}: {100 * ok[col == v].mean():3.0f}%" for v in np.unique(col)))
pairs = [(ok[(light == l) & (thing == t)].mean(), l, t, np.sum((light == l) & (thing == t))) for l in np.unique(light) for t in np.unique(thing)]
worst, l, t, k = min(pairs)
rest = ok[~((light == l) & (thing == t))].mean()
print(f"weakest pair: {t} + {l}: {100 * worst:.0f}% of {k} tries. Everything else: {100 * rest:.0f}%")
```
```out
all together: 83%
  by light dark:  71%   day:  90%   lamp:  89%
  by thing bowl:  92%   glass:  65%   mug:  93%
  by side  left:  82%   right:  84%
weakest pair: glass + dark: 27% of 322 tries. Everything else: 90%
```

The single columns look a bit weak here and a bit weak there. Only the **pair** shows the truth: glass in the dark. You do not need "more data". You need 200 demonstrations with *glasses in the dark*. That is how a factory learns: the exam writes the shopping list for the next round of data.

::: warn The exam wears out
If you look at the exam's result each day and change the robot until it passes, the robot learns *the exam*. Keep a second, secret exam that is opened only before an important decision (chapter 35).
:::

::: nv How the three fit together
Isaac Capture feeds the loop with demonstrations. Isaac Lab Mimic and Cosmos multiply them. OSMO moves the jobs through data centre, workstation and robot. Arena gives marks. The weak pairs of the exam go back to Capture. It is the loop of chapter 36, now with names for the arrows.
:::

::: try Build it with what you have
You need no cluster for the idea. Write a shell script with four steps (`make_data.py`, `train.py`, `test.py`, `report.py`). Each step writes a folder with date and settings and skips itself when its result already exists. Kill it in the middle. Start it again. If it goes on where it stopped, you have understood this chapter.
:::

::: job
**"How do you turn a research script into a pipeline?"** Freeze the environment in a container. Cut the script into steps with clear files between them. Make each step repeatable and able to continue. Write down versions of code, data and settings. Add a small test run that takes three minutes and is done before each big one. Then the exam with a table by condition, not one number. Finally cost: which step is on the critical path, and which GPU is idle?
:::

::: can
- I can say what Capture, OSMO and Arena do, each in one sentence.
- I can explain the critical path with jam.
- I can say why one tests a policy that does nothing.
- I can find a hidden weakness by looking at pairs of conditions.
:::

::: quiz
Q: Six machines are not faster than three. Why?
A: The longest chain of jobs that wait for each other decides. More machines do not shorten it.
Q: The camera is 80 ms older than the joint angles in all recordings. What will the policy learn?
A: To react to old pictures. In the real world it will act at the wrong moment.
Q: A policy that does nothing gets 30% in your test. What does this tell you?
A: In 30% of the cases the task is already solved at the start or the success check is wrong. Repair the test.
Q: What is better: "83%" or a table by light and thing?
A: The table. It tells you which data to record next.
:::
