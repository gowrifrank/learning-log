# Projects that prove it
> Thirty projects from one weekend to three months, and how to write them up so that somebody reads them.

::: story The two shoeboxes
At the science fair stand two shoebox robots. The first has blue lights and a sign: "MY ROBOT IS VERY SMART."

Bolt has no lights. Next to him lies a sheet of paper: *Bolt drives to the red mug. 17 of 20 tries. He fails when the sun shines on the floor. Here is a photo of the three failures. Next week I will try a hood over his eye.*

An engineer walks past the lights and stays at the sheet of paper for a quarter of an hour.
:::

## What a project must have

A project is not "I used Isaac Lab". A project is a **question with an answer**. Six things belong to it:

| Part | Example |
|---|---|
| **1. One sentence** | "A robot dog climbs steps of 15 cm that it cannot see." |
| **2. A number that decides** | "in 90 of 100 trials on stairs it has never met" |
| **3. A simple rival** | "compared with the standard walking policy: 31 of 100" |
| **4. A film** | 40 seconds, the best *and* the worst trial |
| **5. The failures, sorted** | "7 slipped on the edge, 3 stood still" |
| **6. One command to repeat it** | `python run.py --seed 1` |

The third part is the one that is most often missing. Without a simple rival nobody can know if 90 is a lot. Perhaps the stupid solution also gets 88.

## Thirty projects

Sizes: **W** = a weekend, **M** = two to four weeks in the evenings, **L** = two to three months.

**Foundations**

| # | Project | Size | The number that decides |
|---|---|---|---|
| 1 | Two-joint arm on the screen that follows the mouse (chapter 12) | W | largest error in mm |
| 2 | PID line follower with noise and delay (15) | W | seconds per round, without leaving the line |
| 3 | Balancing pole with LQR against PID (16) | W | biggest push it survives |
| 4 | Particle filter that finds a robot in a map (24) | W | seconds until it knows its place |
| 5 | Path planner A* against RRT on 100 random maps (18) | W | length and time, both |
| 6 | Camera calibration of your own phone (22) | W | average error in pixels |

**Robots of every shape, in simulation**

| # | Project | Size | The number that decides |
|---|---|---|---|
| 7 | Robot dog on rough ground (55) | M | metres walked before the first fall |
| 8 | The same dog with a broken leg motor | M | speed with 3 good legs against 4 |
| 9 | Humanoid that stands when it is pushed (53, 54) | M | biggest push in N·s that it survives in 95% |
| 10 | Humanoid that copies a dance from a motion file | L | average joint error, falls per minute |
| 11 | Six-legged spider that changes its gait with the speed (56) | M | energy per metre for each gait |
| 12 | Drone through a row of rings in wind (58, 59) | M | rings per minute, crashes per 100 |
| 13 | Swarm of 50 that covers a field (65) | W | time to see 95% of the field |
| 14 | Hand that turns a cube between the fingers (64) | L | turns before it falls |
| 15 | Quadruped with an arm that opens a door | L | doors opened of 100, five handle shapes |
| 16 | Snake or soft robot in a pipe (63) | M | smallest pipe it gets through |

**Seeing and data**

| # | Project | Size | The number that decides |
|---|---|---|---|
| 17 | 5,000 artificial pictures of one object; train a detector; test on 200 real photos (41) | M | hits on *real* photos |
| 18 | The same with and without randomised light: what helps? | W | difference on the same 200 photos |
| 19 | Your own room as a 3D scan and as a simulated scene | M | error of 10 distances measured by hand |
| 20 | Slippery, shiny, transparent: which depth camera model fails where? | W | share of missing pixels per material |

**Learning by showing**

| # | Project | Size | The number that decides |
|---|---|---|---|
| 21 | Small arm copies 50 demonstrations: fold, sort, pour or press (32) | M | successes of 50, new places |
| 22 | How many demonstrations are enough? 10, 25, 50, 100 | M | a curve instead of a number |
| 23 | Fine-tune an open robot model on your task (47) | L | gain against training from zero |
| 24 | Teach by simulation: 10 human demonstrations made into 1,000 | L | success with 10 / with 1,000 |

**Systems**

| # | Project | Size | The number that decides |
|---|---|---|---|
| 25 | ROS 2 robot that drives through a flat on its own (27) | M | rounds without help |
| 26 | The same policy on a big graphics card and on a Jetson (46) | M | ms per answer, W, success rate |
| 27 | Digital twin of a small hall with three stations (50) | M | parts per hour, before and after |
| 28 | Asset checker that tests 100 OpenUSD files (38) | W | mistakes found, false alarms |
| 29 | A nightly exam that tests a policy by itself (28, 49) | M | hours until a mistake is noticed |
| 30 | Safety layer around a clever policy (51) | M | dangerous moments with and without |

**How to choose:** take one from *foundations*, one from a robot shape that you love, one from *systems*. Three finished projects of different kinds show more than ten walking dogs.

## A notebook that never forgets

After two weeks nobody knows any more which run was which. Let the computer write the diary. This is the whole tool:

```python
import json, hashlib, statistics, tempfile, pathlib, random
class Diary:
    """one line per run: settings, result, and a short fingerprint of the settings"""
    def __init__(self, path): self.path = pathlib.Path(path)
    def add(self, settings, result):
        mark = hashlib.sha256(json.dumps(settings, sort_keys=True).encode()).hexdigest()[:6]
        with self.path.open("a") as f: f.write(json.dumps({"mark": mark, **settings, "result": result}) + "\n")
        return mark
    def table(self, by, over="seed"):
        runs = [json.loads(line) for line in self.path.read_text().splitlines()]
        for value in sorted({r[by] for r in runs}):
            got = [r["result"] for r in runs if r[by] == value]
            print(f"  {by} = {value:<5} {len(got)} runs   middle {statistics.mean(got):5.1f}   from {min(got):5.1f} to {max(got):5.1f}")

def experiment(push, seed):                                       # stands for your real training
    rng = random.Random(seed * 1000 + int(push * 10))
    return 60 + 25 * push - 18 * push**2 + rng.gauss(0, 4)

with tempfile.TemporaryDirectory() as d:
    diary = Diary(d + "/diary.jsonl")
    for push in (0.0, 0.5, 1.0):
        for seed in range(5):
            diary.add({"push": push, "seed": seed, "steps": 2000}, round(experiment(push, seed), 1))
    diary.table("push")
    print("first line:", diary.path.read_text().splitlines()[0])
```
```out
  push = 0.0   5 runs   middle  58.0   from  50.8 to  63.8
  push = 0.5   5 runs   middle  66.0   from  59.4 to  73.9
  push = 1.0   5 runs   middle  65.4   from  63.2 to  70.0
first line: {"mark": "1463a2", "push": 0.0, "seed": 0, "steps": 2000, "result": 63.8}
```

Three habits are hidden in these few lines: **each setting is written down**, **each setting runs with several seeds**, and you see the **range**, not only the middle. If the ranges overlap a lot, you have not found anything yet. Here: *some* push is probably better than none. But if 0.5 or 1.0 is better, nobody can say after five runs, although 66.0 looks bigger than 65.4.

## The page that somebody reads

Most visitors look at your project for less than a minute. So build the page like a newspaper: the most important thing at the top.

```flow
Film | the first thing one sees, 10 to 40 seconds
One sentence | what the robot does and how well
Table | your number next to the simple rival
How it works | one drawing, five sentences
Repeat it | one command, tested on an empty computer
What fails | sorted, with pictures
What I would do next | shows that you think ahead
```

::: warn Four things that ruin good projects
**Secret sauce:** "trained with special tricks" makes people suspicious. **Only the best run:** say how many tries the film shows. **Other people's work without a name:** write clearly what you took (robot model, reward, code) and what is yours. **Too big:** a finished small thing always beats an unfinished giant.
:::

## Help in other people's projects

The fastest school is the workshop of others. Isaac Lab, Newton, LeRobot, Warp, ROS 2 and Nav2 are open; everyone may repair something. Climb slowly:

1. Use it. Write down *every* place where you stumbled.
2. Repair one sentence in the instructions. (Yes, this counts. You learn how the project works together.)
3. Report a mistake so well that others can repeat it: version, command, what you expected, what happened.
4. Repair a small mistake and add a test.
5. Add an example that you would have liked to have at the beginning.

::: try The one-page fair
Take anything you have already made, even something small. Write the seven parts of the page above in thirty minutes. Then show it to somebody for exactly one minute, take it away and ask: "What does it do? How well?" If they can answer both, the page is good.
:::

::: nv
For 7 to 16 the shortest way is an **Isaac Lab** example that already exists: change *one* thing (the ground, the robot, the task) and measure the difference. For 17 to 20 use **Replicator** in Isaac Sim; for 28 the **OpenUSD** Python tools; for 23 the open **GR00T** code. Always write the version of each tool on the page, because they change fast.
:::

::: job
**"Tell me about a project."** Use five sentences: *what* it should do, *why* that is hard, *what you did*, *the number* against the rival, *what surprised you*. Then stop and let them ask. The best second question that you can hope for is "Why did it fail there?", and you have the sorted list.
:::

::: can
- I can name the six parts of a project that proves something.
- I can choose three projects of different kinds and say which number decides.
- I can write every run into a diary with settings and seeds.
- I can build a page that is understood in one minute.
:::

::: quiz
Q: Your dog policy walks 90 of 100 trials. What is missing before this is a result?
A: A simple rival on the same 100 trials, and the number of seeds or repetitions behind it.
Q: Why should the film also show a failure?
A: It shows that you looked at your failures and that your numbers are honest. The questions about it are the best part of the talk.
Q: Setting A gives 70 to 82, setting B gives 74 to 84. Is B better?
A: Not shown yet. The ranges overlap; run more seeds.
Q: What is the best first contribution to an open project?
A: Something small that you stumbled over yourself, for example an unclear sentence in the instructions.
:::
