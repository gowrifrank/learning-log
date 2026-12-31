# The brain: computers, loops and layers
> Fast reflexes at the bottom, slow thinking at the top. Just like you.

::: story The hot stove
Tara touches the hot stove. Her hand is back before she even feels the pain. That reflex never went to her brain; it turned around in the spine, because the way was shorter.

*Then* the brain arrives: "Ouch. The stove is hot. I should cook with grandfather next time."

A robot is built in the same way. Fast, simple loops sit near the motors. Slow, clever ones sit above. If the clever part takes a second to think, the reflexes still keep the robot from falling.
:::

## The layers of a robot's mind

```layers
Mission · about once a minute | "Bring the medicine to room 12." Often a language model or a fleet system.
Task plan · about once a second | "Take the box, drive, open the door, hand it over."
Skill or motion plan · 1 to 10 per second | "Move the hand to the handle without hitting the frame."
Policy or controller · 20 to 100 per second | "Next joint targets, please." Learned policies live here.
Joint control · 500 to 1,000 per second | "Push with 3.2 newton-metres."
Motor current · 10,000 or more per second | Electronics in the motor driver.
```

::: key
**The higher the layer, the slower and the cleverer.** Each layer gives a goal to the one below and trusts it to handle the details. If you know this picture, you can place any robot software in seconds.
:::

## Hertz: how often?

**Hertz (Hz)** means *times per second*. 50 Hz means every 20 milliseconds. Your program has a **time budget** at each step:

```python
for name, hz in [("vision", 30), ("policy", 50), ("joint control", 1000)]:
    print(f"{name:14s} {hz:5d} Hz = {1000 / hz:6.2f} ms for everything")

budget = 1000 / 50
work = {"read sensors": 2.0, "neural network": 9.5, "safety check": 0.5, "send command": 1.0}
used = sum(work.values())
print(f"policy loop uses {used:.1f} of {budget:.0f} ms, {budget - used:.1f} ms left")
```
```out
vision            30 Hz =  33.33 ms for everything
policy            50 Hz =  20.00 ms for everything
joint control   1000 Hz =   1.00 ms for everything
policy loop uses 13.0 of 20 ms, 7.0 ms left
```

What if the network once needs 25 ms? Then the robot repeats an old command, or shakes. So we care about the **worst** time, not the average. A system that promises its worst time is called **real-time**. Real-time does not mean fast. It means *never late*.

::: story The slow train that is always on time
One train needs 40 minutes, always. The other needs 25 minutes, but sometimes 90. For a wedding you take the first one. Motor control is a wedding.
:::

## The computers inside

| Part | Good at | In a robot |
|---|---|---|
| Microcontroller (MCU) | one small job, exactly on time | motor drivers, reading encoders |
| CPU | many different jobs, one after the other | planning, ROS 2, decisions |
| GPU | the same small job on thousands of numbers at once | vision, neural networks, simulation |
| Special units (NPU, video encoder) | one kind of maths with little power | camera streams |

*A CPU is one professor. A GPU is a stadium of school children, each doing one simple sum. For one hard question ask the professor. To colour a million pixels ask the stadium.*

## The delay chain

What happens from light to movement?

```flow
Camera | 17 ms exposure
Transfer | 5 ms
Network | 15 ms
Wait for tick | 0–20 ms
Motor | 15 ms to react
```

Altogether around 60 ms. A ball that flies 5 m/s moves 30 cm in that time. There are three honest answers to delay:

1. **Make it shorter**: smaller network, better camera setup.
2. **Predict**: aim where the ball will be, not where it was.
3. **Train with it**: put the same delay into the simulation, so that the policy learns to live with it.

```python
speed, delay = 5.0, 0.060
print(f"without prediction we are {100 * speed * delay:.0f} cm behind")
seen_position = 2.00
print(f"seen {seen_position:.2f} m, aim at {seen_position + speed * delay:.2f} m")
```
```out
without prediction we are 30 cm behind
seen 2.00 m, aim at 2.30 m
```

## State machines: the simplest good brain

Most working robots have a **state machine** somewhere: a list of states and rules for changing between them.

```python
def next_state(state, sees_cup, holding, at_table):
    if state == "SEARCH":  return "REACH" if sees_cup else "SEARCH"
    if state == "REACH":   return "CARRY" if holding else "REACH"
    if state == "CARRY":
        if not holding:    return "SEARCH"          # we dropped it!
        return "RELEASE" if at_table else "CARRY"
    if state == "RELEASE": return "SEARCH"

state, history = "SEARCH", ["SEARCH"]
events = [(0,0,0), (1,0,0), (1,1,0), (0,0,0), (1,0,0), (1,1,0), (1,1,1)]   # it drops the cup once
for e in events:
    state = next_state(state, *e)
    history.append(state)
print(" > ".join(history))
```
```out
SEARCH > SEARCH > REACH > CARRY > SEARCH > REACH > CARRY > RELEASE
```

Look at the line *we dropped it!* Beginners write only the happy way. **Engineers write what happens when it goes wrong.** For large robots a **behaviour tree** does the same job with less spaghetti: small reusable tasks, tried in order.

## The new brains

In the last few years the middle layers have been growing together. A **vision-language-action model** (VLA) takes camera pictures and a sentence and gives movements directly. Many teams split it in two, like the stove story:

- **System 2**, slow: understands the scene and the instruction, a few times a second.
- **System 1**, fast: turns that understanding into smooth movements, 50 or more times a second.

You will build small versions of both in part 6.

::: nv
Isaac GR00T follows this idea: a vision-language model looks and understands, and an action network makes the motion. On the robot they run on a Jetson computer; the joint loops below still run in the robot's own controllers.
:::

::: job
**"What is the difference between fast and real-time?"** Fast is a good average. Real-time is a guaranteed worst case. Give an example of what breaks real-time: memory allocation in the loop, writing logs to disk, garbage collection in Python, another program on the same core.
:::

::: can
- I can draw the layers of a robot's brain with a rate for each.
- I can calculate the time budget from hertz.
- I can explain real-time with trains.
- I can write a small state machine that also handles a mistake.
:::

::: quiz
Q: A loop runs at 200 Hz. How many milliseconds does it have?
A: 5 ms.
Q: Why does joint control not run inside the large neural network?
A: The network is too slow and not regular enough. Joint control needs 500 to 1000 steps a second with a guaranteed time.
Q: Name three answers to a delay of 100 ms.
A: Make it shorter, predict ahead, and train the policy with the same delay in simulation.
Q: Which chip would you use for reading an encoder exactly every 0.1 ms?
A: A microcontroller.
Q: What did the state machine do when the cup fell?
A: It noticed that it holds nothing and went back to SEARCH.
:::
