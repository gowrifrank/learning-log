# What is a robot?
> A machine that senses, thinks and acts, again and again, many times each second.

::: story The kettle, the fan and the vacuum cleaner
Tara walks through the house with a notebook and one question: *are you a robot?*

The **kettle** boils water and clicks off. It feels heat with a small metal strip and acts once. "Almost," she writes.

The **ceiling fan** turns and turns. It feels nothing. It would turn just the same with nobody in the room. "No."

The **robot vacuum cleaner** bumps into her foot, stops, turns, and tries another way. It felt her, it decided, it moved, and it does so all day. "**Yes!**"
:::

## The loop that makes a robot

Every robot, from a vacuum cleaner to a Mars rover, runs this loop:

```flow
Sense | What is happening?
Think | What should I do?
Act | Do a small piece of it
~ and again, 10 to 1000 times each second
```

- **Sense:** sensors turn the world into numbers. A camera gives colours, a wheel counter gives turns.
- **Think:** a program turns those numbers into a decision.
- **Act:** motors turn the decision into movement. The movement changes the world, so the robot must sense again.

The word for going round this loop is **closed loop**. A fan is **open loop**: it acts without looking. Remember these two words. Half of robotics is about closing loops well.

::: key
A robot is not special because it moves. It is special because it **looks at the result** of its movement and corrects itself.
:::

## Your first robot, in twelve lines

Bolt stands in a corridor 10 metres from a wall. It has one sensor (distance to the wall) and one motor. It should stop 1 metre from the wall.

```python
position = 0.0                 # metres from the start
WALL = 10.0
for step in range(8):
    distance = WALL - position          # SENSE
    if distance > 1.0:                  # THINK
        move = min(2.0, distance - 1.0)
    else:
        move = 0.0
    position += move                    # ACT
    print(f"step {step}: wall is {distance:.1f} m away, I move {move:.1f} m")
```
```out
step 0: wall is 10.0 m away, I move 2.0 m
step 1: wall is 8.0 m away, I move 2.0 m
step 2: wall is 6.0 m away, I move 2.0 m
step 3: wall is 4.0 m away, I move 2.0 m
step 4: wall is 2.0 m away, I move 1.0 m
step 5: wall is 1.0 m away, I move 0.0 m
step 6: wall is 1.0 m away, I move 0.0 m
step 7: wall is 1.0 m away, I move 0.0 m
```

That is a real robot program. The sensor is pretend, but the shape, *sense, think, act, repeat*, is the same in a warehouse robot.

Now break it. What if somebody moves the wall to 7 metres at step 3? This program still stops in the right place, because it looks again at every step. A program that says "drive 9 metres" would crash. **That is the power of the closed loop.**

## Four ways to think

| Way | How it decides | Example | Good | Weak |
|---|---|---|---|---|
| Fixed program | "Do these moves" | welding arm in a car factory | exact and fast | blind when something moves |
| Rules | "If this, then that" | vacuum cleaner | easy to understand | too many cases in a messy world |
| Planning | thinks ahead with a map or model | delivery robot | can explain why | needs a good model |
| Learning | copies examples, or tries millions of times | a hand that folds shirts | copes with mess | needs data, and hard to check |

Good robots mix them. A humanoid may use a learned brain to choose the grasp, a planner to avoid the table, and a fixed safety rule that stops everything when a person comes close.

## Where robots work today

| Place | Robots | Why there |
|---|---|---|
| Factories | arms for welding, painting, packing | the same work, exact, all night |
| Warehouses | driving robots that carry shelves, picking arms | long distances, many parcels |
| Hospitals | surgery robots led by a surgeon | very small, steady movements |
| Fields | weeding and harvesting machines | few workers, large areas |
| Roads | self-driving cars | a robot with four wheels and many eyes |
| Homes | vacuum cleaners, lawn mowers | simple jobs, one floor |
| Space, sea | rovers, diving robots | no place for people |

::: fun Where the word comes from
*Robot* comes from the Czech word *robota*, which means forced work. The writer Karel Čapek used it in a play from 1920. His brother Josef suggested the word.
:::

## Why everybody talks about physical AI now

For fifty years robots were strong and blind. A factory arm could place a car door within a tenth of a millimetre, but only if the door was always in the same place. Three things changed:

1. **AI that sees and understands.** Networks can tell a cup from a bowl in any light.
2. **Fast simulation.** One graphics processor can run thousands of robots at once. A robot can practise for years in one night.
3. **Large models for action.** The recipe behind chatbots, *learn from very much data*, now works on movement too.

```bars
Text for language models | 100 | the internet is full of it
Video of people working | 30 | a lot, but nobody wrote down the forces
Real robot recordings | 3 | rare and expensive
```

The bars are a sketch, not a measurement, but they show the central problem: **robots have very little data**. Simulation, synthetic data and learning from human video, which fill half of this book, are three answers to that one problem.

::: nv
NVIDIA describes the work as three computers: one to **train** the brain (DGX), one to **simulate** the world (RTX graphics cards with Omniverse and Isaac), and one **inside the robot** (Jetson). Chapter 36 is the full map. Keep the picture: *train, simulate, run*.
:::

::: try Robot detective, 10 minutes
Choose five machines around you: lift, washing machine, traffic light, phone, car. For each write what it senses, what it decides and what it moves. Then decide: open loop or closed loop?
:::

::: can
- I can explain sense, think, act with an example from my home.
- I can say what closed loop means and why it matters.
- I can name four ways a robot can decide, with one weakness for each.
- I can say why robot data is the bottleneck of physical AI.
:::

::: quiz
Q: A traffic light changes every 60 seconds, no matter how many cars wait. Open or closed loop?
A: Open loop. It acts by a clock and does not look at the cars. With a sensor in the road it becomes closed loop.
Q: In the corridor program, which line is "think"?
A: The if/else block that chooses the size of the move.
Q: A car factory arm repeats the same weld perfectly. What happens if the door is 3 cm to the left?
A: It welds in the wrong place. A fixed program does not look, so it cannot correct.
Q: What are the three things that made physical AI possible now?
A: AI that understands images, fast simulation on GPUs, and large models that learn actions from much data.
:::
