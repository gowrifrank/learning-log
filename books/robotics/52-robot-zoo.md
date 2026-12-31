# The robot zoo: which body for which job?
> Wheels, two legs, four legs, six legs, wings, fins or no legs at all. Every shape is an answer to a question.

::: story The animal game
It rains again. Tara and grandfather play a game. He names a place, she names the animal that would win there.

"A flat road." — "A horse!" — "Too tired after an hour. A wheel wins, but nature never invented a good one."

"A mountain." — "A goat." — "A wall." — "A spider." — "A river." — "A fish." — "The top of a tree, quickly." — "A bird!"

"A house with stairs, doors, cups and light switches?" Tara looks at her own two hands. "… Me."

"Now you know why there is no best robot," says grandfather. "There is only a best robot **for a place**."
:::

## The big family

| Shape | Loves | Hates | Famous kind | Chapter |
|---|---|---|---|---|
| Arm on a table | one place, many repeats | moving away | factory arms | 11–19 |
| Wheels | flat floors | stairs, mud | delivery and warehouse robots | 20, 61 |
| Two legs (**biped**) | stairs, narrow places | being pushed | walking machines | 53 |
| **Humanoid** | places built for people | long battery days | robots with two arms and two legs | 54 |
| Four legs (**quadruped**) | rough ground, inspection | carrying very heavy things | robot dogs | 55 |
| Six and more legs | very rough ground, losing a leg | high speed | spider and insect robots | 56 |
| Hopping, balancing, wheels on legs | speed plus stairs | standing still without power | wheel-legged robots | 57 |
| **Drone** | looking from above, distance | heavy loads, wind, long flights | quadcopters | 58, 59 |
| Car | roads, people, goods | surprise | self-driving cars | 60 |
| Boat and submarine | water | radio silence under water | ocean gliders, inspection robots | 62 |
| Snake, soft, tiny, modular | pipes, bodies, ruins | strong forces | special machines | 63 |
| Hand | everything you can hold | being cheap | five-finger hands | 64 |
| Swarm | big areas, broken members | exact single jobs | drone shows, warehouse fleets | 65 |
| Worn on the body | helping people | being uncomfortable | exoskeletons, prostheses | 66 |

Nothing in chapters 1 to 35 was only for arms. Frames, control, estimation, planning and learning are the same in a spider and in a submarine. **What changes is the body, and the way the world pushes back.**

## The price of moving

How can we compare a drone and a dog fairly? Engineers ask: *how much energy to carry one unit of weight one metre far?* It is called the **cost of transport**:

```formula
CoT = power / (weight × speed) = P / (m · g · v)
```

*Watts, divided by kilograms times gravity times metres per second.* The number has no unit. Small is good.

```python
robots = [  # name, power W, mass kg, speed m/s, battery Wh  (invented, but typical sizes)
    ("wheeled carrier", 80, 40, 1.5, 500),
    ("robot dog", 200, 15, 1.2, 240),
    ("humanoid", 350, 35, 1.0, 450),
    ("quadcopter", 250, 1.5, 10.0, 90),
    ("bicycle + human", 100, 85, 5.0, 0),
]
for name, p, m, v, wh in robots:
    cot = p / (m * 9.81 * v)
    far = f"{wh / p:4.1f} h, {wh / p * v * 3.6:5.1f} km" if wh else "one breakfast"
    print(f"{name:16s} CoT {cot:5.3f}   one battery: {far}")
```
```out
wheeled carrier  CoT 0.136   one battery:  6.2 h,  33.8 km
robot dog        CoT 1.133   one battery:  1.2 h,   5.2 km
humanoid         CoT 1.019   one battery:  1.3 h,   4.6 km
quadcopter       CoT 1.699   one battery:  0.4 h,  13.0 km
bicycle + human  CoT 0.024   one battery: one breakfast
```

The bicycle is one of the most efficient travellers ever built. The drone pays a lot per kilogram, but it is fast, so its battery still takes it far. Legs pay for every step, because each leg is lifted, stopped and thrown forward again.

::: key Legs are not for saving energy
Legs are for places where wheels cannot go. If the floor is flat, choose wheels. Always. The robot world would save a lot of money if everybody read this sentence.
:::

## Why some bodies stand without thinking

A table stands when you switch off the light. A broom on your palm does not. That is the most important border in the zoo:

- **Statically stable:** if everything stops, it stays up. Wheeled carriers, six-legged robots that walk slowly, arms bolted to a table.
- **Dynamically stable:** it stays up only because it keeps correcting. Bipeds, running dogs, two-wheeled balancing robots, drones.

| | Static | Dynamic |
|---|---|---|
| Computer crashes | stands there | falls |
| Speed on rough ground | slow | fast |
| Control rate needed | 50 Hz is fine | 200 to 1,000 Hz at the lowest level |
| Safety plan | cut the power | sit down or land first, *then* cut the power |

## How many motors?

Each joint costs money, weight, energy and one more thing that breaks. Count:

```bars
quadcopter | 4 | 4 motors
arm with gripper | 7 | 6 + 1
robot dog | 12 | 4 legs × 3
six-legged spider | 18 | 6 legs × 3
humanoid, simple | 23 | legs 12, arms 8 to 10, waist 1 to 3
humanoid with hands | 43 | and more with full hands
```

A drone has **4 motors but can move in 6 ways** (three directions, three rotations). It cannot choose all six freely: to fly forward it must tilt. A machine with fewer motors than ways to move is called **underactuated**. Walking robots are underactuated too: no motor connects them to the floor. They can only push, and only with friction.

An arm with 7 joints has the opposite: one more than the 6 that a hand pose needs. It is **redundant**, and may move its elbow while the hand stays still (chapter 13).

## A helper for choosing

Good engineers make the choice visible. Give each place some weights, give each body some points, multiply, add. The numbers are opinions. But written opinions can be discussed.

```python
import numpy as np
bodies = ["wheels", "two legs", "four legs", "six legs", "drone"]
#               flat  stairs  rubble  load  hands  time  cheap      0 = bad, 3 = great
points = np.array([[3,    0,      0,     3,    1,     3,    3],
                   [2,    3,      1,     1,    3,     1,    0],
                   [2,    3,      3,     1,    1,     1,    1],
                   [1,    2,      3,     2,    1,     1,    1],
                   [3,    3,      3,     0,    0,     0,    3]])
places = {"hospital corridor":     [3, 0, 0, 2, 1, 3, 2],
          "old house, five floors": [1, 3, 0, 1, 3, 1, 1],
          "forest path, sensors":  [0, 1, 3, 1, 0, 2, 1],
          "look at a bridge":      [0, 1, 3, 0, 0, 0, 1]}
for place, w in places.items():
    score = points @ np.array(w)
    order = np.argsort(-score)
    print(f"{place:23s}", ", ".join(f"{bodies[i]} {score[i]}" for i in order[:3]))
```
```out
hospital corridor       wheels 31, drone 15, four legs 14
old house, five floors  two legs 22, four legs 17, wheels 15
forest path, sensors    six legs 16, four legs 16, drone 15
look at a bridge        drone 15, four legs 13, six legs 12
```

Change one weight and look how the order changes. If a small change turns the winner around, the decision is not clear, and a **prototype** is worth more than a longer meeting.

::: warn Three mistakes in choosing a body
- Starting with the robot ("we bought a humanoid, what can it do?") and not with the job.
- Copying an animal in every detail. Birds flap because they have muscles, not propellers. Take the *idea*, not the costume.
- Forgetting the person who must repair it on a Monday morning.
:::

## Mixed bodies

The most useful new machines mix shapes: wheels at the ends of legs, an arm on a robot dog, a drone that can drive, a boat that carries a submarine. A mixed body takes the good side of both and the *weight* of both. Ask what each part does on an average day. If the legs are used on 2% of the way, maybe one ramp is cheaper.

::: nv One toolbox, many bodies
In **Isaac Lab** the same training code runs with robot dogs, bipeds, humanoids, arms, hands and quadcopters: you exchange the robot file and the rewards. That is why this part of the book is possible at all. Look into the list of ready environments in the documentation and count the bodies.
:::

::: job
**"A customer wants to inspect a chemical plant with stairs every night. Which robot?"** Do not name a robot first. Ask: how far, which stairs, what must be measured, are explosive gases possible, who repairs it, what happens if it stops? Then compare two or three bodies in a table, name the risks, and suggest a small test on site. Experts are recognised by their questions.
:::

::: can
- I can name ten robot shapes and one good place for each.
- I can calculate the cost of transport and say it in words.
- I can explain static and dynamic stability with a table and a broom.
- I can say what underactuated and redundant mean.
:::

::: quiz
Q: A 20 kg robot uses 100 W at 1 m/s. What is its cost of transport?
A: 100 / (20 · 9.81 · 1) ≈ 0.51.
Q: Why does a drone need only 4 motors although it can move in 6 ways, and what is the price?
A: It is underactuated: it cannot control all six freely. To move sideways it must tilt first.
Q: A robot must survive a computer crash without falling. Which stability do you want?
A: Static stability: enough feet or wheels on the floor, with the centre of mass above the area between them.
Q: When should you choose legs?
A: When the way has steps, gaps or rough ground that wheels cannot manage. On flat floors wheels win.
:::
