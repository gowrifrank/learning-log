# GR00T: an open brain for humanoids
> See, listen, act: the family of robot models you can download and teach yourself.

::: story The exchange student
A student from far away comes to Tara's school. She has never been in this kitchen. But she has been in *hundreds* of kitchens, in films, at friends', at home.

"The cups are up there," says Tara. That is enough. The student needs no lesson about what a cup is, how one holds it, or that water should stay inside.

Two days later she knows the kitchen as if she had been born in it.

GR00T is meant to be such a student: it has seen a lot, and you teach it only the last bit.
:::

Read chapter 33 first (what a VLA is) and chapter 32 (learning from demonstrations).

## The word

**Isaac GR00T** is NVIDIA's name for everything around foundation models for humanoids: the **models**, the **data** and data tools, the **body control**, and a **reference robot**. It is spoken like the tree from the film. The zeros are correct.

## The family tree

| Model | When | What was new |
|---|---|---|
| **N1** | March 2025 | first open one, 2 billion numbers: slow thinker plus fast mover |
| **N1.5** | May 2025 | 3 billion, better at following words |
| **N1.6** | December 2025 | newer eyes and a stronger action part |
| **N1.7** | 2026 | 3 billion, learned from 20,000 hours of human video, first licence that allows products |
| **GR00T 2** | announced November 2026 | a **world-action model**: it dreams the next pictures *and* the actions |

*(As of December 2026. For GR00T 2 the paper is out and the code was announced; look at the [project page](https://research.nvidia.com/labs/gear/gr00t-2) for what you can really download today.)*

## Inside N1.7

```flow
Camera pictures + sentence | "put the cup on the tray"
Vision-language model | understands the scene (about 2 billion numbers)
Action transformer | + where are my joints? + which body am I?
Flow matching | turns random noise into a chunk of future actions, in a few steps
Robot | plays the actions, then asks again
```

You know each brick: the transformer from chapter 30, flow matching from chapter 33, action chunks from chapter 32. **The new thing is not a brick. It is the amount and the mixture of the food.**

## One brain, many bodies

How can the same network steer an arm with 7 joints and a humanoid with 40? Each body gets its own small **adapter** at the entrance (my joints → common language) and at the exit (common language → my joints). The large middle is shared. A new robot needs only a new adapter and a bit of practice. This name tag of the body is called the **embodiment tag**.

## Why "relative" matters

N1.7 says "move the hand 3 cm forward *from where it is*", not "move the hand to x = 0.62". Why? Let us teach the same demonstrations in both ways and then move the whole scene, table, cup and starting hand, to another place. (The learner here is very simple: it does what it did in the most similar examples.)

```python
import numpy as np
rng = np.random.default_rng(0)
n = 1500
hand = rng.uniform([.3, -.2], [.5, .2], (n, 2)); cup = rng.uniform([.45, -.25], [.75, .25], (n, 2))
sees = cup - hand                                                 # the camera sits on the hand: it sees the difference
absolute, relative = cup.copy(), sees.copy()                      # two ways to write down the same lesson
def similar(query, known, answers, width=.03):
    w = np.exp(-((query[:, None] - known[None])**2).sum(-1) / (2 * width**2)) + 1e-12
    return (w[..., None] * answers[None]).sum(1) / w.sum(1, keepdims=True)
def test(shift):
    h = rng.uniform([.3, -.2], [.5, .2], (400, 2)) + shift; c = rng.uniform([.45, -.25], [.75, .25], (400, 2)) + shift
    s = c - h
    to_abs = similar(np.hstack([h, s]), np.hstack([hand, sees]), absolute)
    to_rel = h + similar(s, sees, relative)
    return [100 * np.median(np.linalg.norm(p - c, axis=1)) for p in (to_abs, to_rel)]
for shift in ([0, 0], [0, .1], [0, .2], [.15, .3]):
    a, r = test(np.array(shift))
    print(f"everything moved by {100 * np.hypot(*shift):3.0f} cm:  absolute misses the cup by {a:4.1f} cm,  relative by {r:3.1f} cm")
```
```out
everything moved by   0 cm:  absolute misses the cup by  1.7 cm,  relative by 0.7 cm
everything moved by  10 cm:  absolute misses the cup by  3.0 cm,  relative by 0.7 cm
everything moved by  20 cm:  absolute misses the cup by  8.0 cm,  relative by 0.6 cm
everything moved by  34 cm:  absolute misses the cup by 22.1 cm,  relative by 0.7 cm
```

The absolute learner has never seen these numbers and gives the answer from the old table. The relative learner does not even notice that something has changed. **Choose the way of writing in which new situations look like old ones.** This sentence is worth more than many extra demonstrations.

## The food

Robots have little data. People have endless data: they cook, repair and tidy up every day, and cameras on glasses film their hands. For GR00T 2 NVIDIA reports this mixture:

```bars
People, filmed from their own eyes | 402.7 | 402,730 hours
Robot, steered by people | 23.5 | 23,500 hours
Hand-held gripper with camera | 10.2 | 10,184 hours
```

400,000 hours are 46 years without sleep. Human video shows *what* happens in the world. The few robot hours show how *this body* does it.

## Below the brain: whole-body control

A model that says "hand to the cup" does not yet stand on two feet. This is done by a **second, much faster network** that knows balance. NVIDIA's open project for it is [GR00T-WholeBodyControl](https://github.com/NVlabs/GR00T-WholeBodyControl) with a model named *SONIC*: trained on over 100 million frames of human motion, it lets a humanoid follow almost any movement that you show it, by headset, by video or by commands from a VLA.

```layers
Slow: what? | GR00T, 2 to 10 times a second | "take the cup, put it on the tray"
Middle: how? | whole-body policy, 50 times a second | legs, waist and arms together, never fall
Fast: hold! | motor boards, 1,000 times or more a second | current, force, limits
```

## Thinking takes time

The network needs perhaps 100 ms for one answer, but the robot wants an action every 20 ms. If you wait, the robot jerks: go, stop, go, stop. The trick: **ask for the next chunk while the old one is still playing.** But then the first actions of the new chunk are already in the past:

```python
def timeline(think_ms, chunk, ask_after, step_ms=20, asks=6):
    """The robot plays a chunk; after 'ask_after' actions it asks for the next one."""
    late = -(-think_ms // step_ms)                                 # actions that are already old when the answer arrives
    wait = max(0, late - (chunk - ask_after))
    used = chunk - late if wait == 0 else chunk
    return late, wait * step_ms, used
print("thinks    chunk   asks after    throw away    robot stands still")
for think, chunk, ask in ((100, 16, 16), (100, 16, 11), (100, 16, 8), (250, 16, 8), (250, 40, 20)):
    late, still, used = timeline(think, chunk, ask)
    print(f"{think:4d} ms  {chunk:4d}    {ask:4d} actions   {late if not still else 0:4d} actions   {still:4d} ms at every chunk")
```
```out
thinks    chunk   asks after    throw away    robot stands still
 100 ms    16      16 actions      0 actions    100 ms at every chunk
 100 ms    16      11 actions      5 actions      0 ms at every chunk
 100 ms    16       8 actions      5 actions      0 ms at every chunk
 250 ms    16       8 actions      0 actions    100 ms at every chunk
 250 ms    40      20 actions     13 actions      0 ms at every chunk
```

First row: the robot asks only when the chunk is empty, and stands still for 100 ms each time. Second row: it asks five actions earlier and moves without a break. A too short chunk with a slow model cannot be saved; you need a longer chunk or a faster computer.

## Teach it your task

*(Version N1.7, Python 3.12. Running it wants a card with 16 GB or more, fine-tuning 40 GB or more; rent one by the hour. [Live guide](https://github.com/NVIDIA/Isaac-GR00T).)*

**Step 1: record.** 50 to 200 good demonstrations in the LeRobot format (chapter 32). Vary the place, the light, the thing.

**Step 2: explain your data.** One extra file tells the model what the numbers mean. For a small arm with a gripper it looks about like this:

```json
{
  "state":  {"arm": {"start": 0, "end": 5}, "gripper": {"start": 5, "end": 6}},
  "action": {"arm": {"start": 0, "end": 5}, "gripper": {"start": 5, "end": 6}},
  "video":  {"front": {"original_key": "observation.images.front"}, "wrist": {"original_key": "observation.images.wrist"}},
  "annotation": {"human.task_description": {"original_key": "task_index"}}
}
```

**Step 3: fine-tune** (`gr00t/experiment/launch_finetune.py`). Hours, not weeks.

**Step 4: test on paper** (`gr00t/eval/open_loop_eval.py`). It compares predicted and shown actions. If this is bad, something is wrong with the data. If it is good, you know only that nothing is broken.

**Step 5: test in the world.** The model runs as a server (`gr00t/eval/run_gr00t_server.py`), your robot asks it over the network. First in simulation, then slowly on the robot, 50 tries, counted honestly (chapter 35).

::: warn The five usual mistakes
1. The camera hangs elsewhere than in the recordings. Two centimetres can be enough.
2. Left and right camera exchanged.
3. Actions recorded in degrees, sent in radians.
4. All demonstrations begin in the same pose. The policy is lost in any other.
5. Judged by the training error. **Only the success in the world counts.**
:::

::: nv The other parts of the family
**Isaac Capture** records demonstrations (chapter 49). **Cosmos** multiplies them (chapter 48). **MotionBricks** helps to put human movement data together. The **reference humanoid** is a complete research robot, based on a Unitree H2 Plus body with a Jetson Thor inside, so that laboratories all over the world can compare their results on the same machine.
:::

::: job
**"When would you NOT use a foundation model?"** When the task is always the same (a taught movement is exact, cheap and explainable). When 99.9% are needed today. When nobody can record demonstrations. When the reaction must come in 5 ms. Then show the middle way: the model decides *what*, classic planning and force control do the exact part, and a safety controller watches both.
:::

::: can
- I can name the parts of N1.7 and what each does.
- I can explain embodiment adapters.
- I can explain relative actions with the moved table.
- I can explain why a robot must ask for the next chunk early.
- I can list the five steps from recording to an honest test.
:::

::: quiz
Q: What is the difference between a VLA and a world-action model?
A: A VLA predicts actions. A world-action model also predicts how the pictures will change, so it carries a dream of the future with it.
Q: Why does human video help a robot that has no human hands?
A: It teaches what happens in the world: how things move, what follows what. The body's own part is learned from fewer robot hours.
Q: Open-loop evaluation is excellent, but the robot fails. How can that be?
A: On paper the policy always gets the perfect pictures of the demonstration. In the world its own small mistakes lead to pictures it never saw.
Q: The model thinks for 200 ms and the robot moves every 20 ms. How many actions at the beginning of the answer are too old?
A: Ten.
:::
