# Vectors: arrows made of numbers
> Where is it, how far, and in which direction? Three questions, one tool.

::: story The treasure map
Grandfather hides a chocolate in the garden and writes a note: *"From the mango tree: 4 steps east, 3 steps north."*

Tara does not walk 4 and then 3. She looks at the paper, thinks, and walks straight: **5 steps**, slightly north of east.

"4 east, 3 north" is a **vector**. The straight way of 5 steps is its **length**. "Slightly north of east" is its **direction**. And notice the beginning of the note, *from the mango tree*. Without it, the note is worthless. That is a **frame**, and it will follow us through the whole book.
:::

## What a vector is

A vector is a list of numbers that belong together. In robots it is usually three: x, y, z, in **metres**.

```formula
p = (x, y, z)
```

It can mean a **place** (the cup is at …), a **movement** (go by …), a **speed** or a **force**. The numbers look the same; you must know which it is.

The right-hand rule tells you where the axes point. Hold up your right hand: thumb = **x**, first finger = **y**, middle finger = **z**, each at a right angle to the others. In robotics the usual choice is: **x forward, y left, z up**.

::: warn Metres and radians
Mix up millimetres and metres once and your robot tries to reach the next village. The rule in this book and in most robot software: **metres, kilograms, seconds, radians.** One full turn is 2π ≈ 6.283 radians, so 180° = π.
:::

## Adding and subtracting

- **Adding** joins two walks: first a, then b.
- **Subtracting** gives the way from one place to another: `target − me`. This is the most used line in robotics.

```python
import numpy as np
hand = np.array([0.30, 0.10, 0.40])
cup  = np.array([0.50, -0.10, 0.10])
way = cup - hand                         # from the hand to the cup
distance = np.linalg.norm(way)           # the length of the arrow
direction = way / distance               # an arrow of length 1
print("way      ", way)
print("distance ", round(distance, 3), "m")
print("direction", np.round(direction, 3))
print("5 cm closer:", np.round(hand + 0.05 * direction, 3))
```
```out
way       [ 0.2 -0.2 -0.3]
distance  0.412 m
direction [ 0.485 -0.485 -0.728]
5 cm closer: [0.324 0.076 0.364]
```

The length is Pythagoras: `√(x² + y² + z²)`. An arrow of length 1 is a **unit vector**: direction only, no distance.

## The dot product: how much do we agree?

```formula
a · b = ax·bx + ay·by + az·bz = |a| |b| cos(angle)
```

*Read it aloud: multiply partners, add up.* For two unit vectors:

| a · b | Meaning |
|---|---|
| 1 | same direction |
| 0 | at a right angle |
| −1 | opposite |

Uses you will meet: Is the gripper pointing down? Is the wall in front of me or behind? How much of my speed goes towards the goal?

```python
down = np.array([0, 0, -1.0])
gripper = np.array([0.0, 0.17, -0.985])
angle = np.degrees(np.arccos(gripper @ down))     # @ is the dot product
print(f"the gripper is tilted by {angle:.1f} degrees")

speed, to_goal = np.array([0.5, 0.5, 0]), np.array([1.0, 0, 0])
print("speed towards the goal:", speed @ to_goal, "m/s")
```
```out
the gripper is tilted by 9.9 degrees
speed towards the goal: 0.5 m/s
```

## The cross product: which way is sideways?

`a × b` gives a new arrow at a right angle to both. Its length is the area between them.

```python
x, y = np.array([1, 0, 0]), np.array([0, 1, 0])
print("x × y =", np.cross(x, y), "  y × x =", np.cross(y, x))
lever, push = np.array([0.6, 0, 0]), np.array([0, 0, -4.9])    # a 0.5 kg cup on a 60 cm arm
print("torque =", np.cross(lever, push))
```
```out
x × y = [0 0 1]   y × x = [ 0  0 -1]
torque = [-0.    2.94  0.  ]
```

Two uses: **torque** (lever × force, the same 2.94 N·m as in chapter 3), and building a missing axis. If you know two axes of a gripper, the cross product gives the third.

::: warn Order matters
x × y points up. y × x points down. For the cross product, changing the order turns the arrow around.
:::

## Many points at once

A depth camera gives thousands of points. Never write a loop over them in Python. Put them in one table with a row for each point:

```python
rng = np.random.default_rng(0)
cloud = rng.uniform(-1, 1, (100_000, 3))              # 100,000 points
d = np.linalg.norm(cloud - np.array([0.2, 0, 0]), axis=1)
print("table:", cloud.shape, " nearest point:", round(d.min(), 3), "m")
print("points closer than 10 cm:", int((d < 0.1).sum()))
```
```out
table: (100000, 3)  nearest point: 0.015 m
points closer than 10 cm: 52
```

This style, *one operation on the whole table*, is called **vectorised**. It is also how a GPU thinks. In Isaac Lab the first number of each table is not points but **robots**: `(4096, 3)` is the position of 4,096 robots.

## Matrices in one minute

A **matrix** is a table of numbers that *does something* to a vector: it turns it, stretches it or mirrors it. The columns tell you where the axes land.

```formula
new = M @ old
```

```python
turn_left = np.array([[0, -1],
                      [1,  0]])          # x goes to (0,1), y goes to (-1,0)
print(turn_left @ np.array([3, 1]))
print(turn_left @ turn_left @ np.array([3, 1]), "after two left turns")
```
```out
[-1  3]
[-3 -1] after two left turns
```

::: key
Read a matrix by its **columns**. Column 1 says where the x arrow goes, column 2 where the y arrow goes. Everything else follows.
:::

::: try Your desk as a coordinate system, 10 minutes
Take the front left corner of your desk as zero, x to the right, y away from you, z up. Measure your cup, your lamp and your phone in metres. Calculate the distance from cup to lamp. Check it with a ruler.
:::

::: can
- I can get the way, distance and direction between two places.
- I can explain the dot product as "how much do we agree".
- I can use the cross product to get a torque or a missing axis.
- I can read a matrix by its columns.
:::

::: quiz
Q: You are at (2, 1) and the goal is at (5, 5). Way and distance?
A: The way is (3, 4) and the distance is 5.
Q: The dot product of two unit vectors is 0. What do you know?
A: They are at a right angle.
Q: How many radians are 90 degrees?
A: π/2, about 1.571.
Q: A table has the shape (4096, 7). In a simulation with many robots, what could that be?
A: 7 joint angles for each of 4,096 robots.
Q: Which axis is up in most robot software, and which is forward?
A: z is up and x is forward (y is left).
:::
