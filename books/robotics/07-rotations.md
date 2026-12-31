# Rotations: which way does it point?
> Position is easy. Turning is where robots, and people, get dizzy.

::: story The book that could not make up its mind
Tara puts a book flat on the table, the cover up. She turns it **forward** by a quarter (like nodding) and then **sideways** by a quarter (like shaking the head). She remembers how it lies.

She starts again and does the same two turns **in the other order**. The book now lies differently!

"Did I do it wrong?" "No," says grandfather. "For walking, the order does not matter: 3 east and 4 north is the same as 4 north and 3 east. For turning, the order matters. That one fact has crashed more robots than thunderstorms."
:::

Do it now with a real book. It takes twenty seconds and it is the most important experiment in this chapter.

## Turning on a flat table

One angle is enough. To turn a point by θ (theta), anticlockwise:

```formula
x' = x·cos θ − y·sin θ
y' = x·sin θ + y·cos θ
```

As a matrix, the columns again tell where the axes go:

```python
import numpy as np
def rot2(deg):
    t = np.radians(deg)
    return np.array([[np.cos(t), -np.sin(t)],
                     [np.sin(t),  np.cos(t)]])

p = np.array([1.0, 0.0])
for deg in (0, 30, 90, 180):
    print(deg, np.round(rot2(deg) @ p, 3) + 0.0)
```
```out
0 [1. 0.]
30 [0.866 0.5  ]
90 [0. 1.]
180 [-1.  0.]
```

## Turning in space

In space there are three basic turns. They have ship names:

| Name | Around | Movement of your head |
|---|---|---|
| Roll | x (forward) | ear to shoulder |
| Pitch | y (left) | nodding yes |
| Yaw | z (up) | shaking no |

There are four ways to write a rotation down. You must know all four, because each program uses another one.

| Way | Numbers | Good | Bad |
|---|---|---|---|
| Rotation matrix | 9 | easy to use: `R @ p` | many numbers, can get "dirty" |
| Euler angles (roll, pitch, yaw) | 3 | people can read it | order confusion, gimbal lock |
| Axis and angle | 3 or 4 | "turn 40° around this arrow" | hard to combine |
| **Quaternion** | 4 | short, safe, smooth between two poses | nobody can read it |

### Rotation matrices

```python
def Rx(d): c, s = np.cos(np.radians(d)), np.sin(np.radians(d)); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(d): c, s = np.cos(np.radians(d)), np.sin(np.radians(d)); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(d): c, s = np.cos(np.radians(d)), np.sin(np.radians(d)); return np.array([[c,-s,0],[s,c,0],[0,0,1]])

spine = np.array([0, 1.0, 0])                        # an arrow along the back of the book
print("nod, then shake:", np.round(Rz(90) @ Rx(90) @ spine, 2) + 0.0)
print("shake, then nod:", np.round(Rx(90) @ Rz(90) @ spine, 2) + 0.0)
R = Rz(30) @ Ry(20) @ Rx(10)
print("undo = transpose:", np.allclose(R.T @ R, np.eye(3)), "  size kept:", round(np.linalg.det(R), 6))
```
```out
nod, then shake: [0. 0. 1.]
shake, then nod: [-1.  0.  0.]
undo = transpose: True   size kept: 1.0
```

Three facts to keep:

1. **Read from right to left.** `Rz @ Rx @ p` first does Rx, then Rz.
2. **The transpose undoes it.** `R.T` is the turn back. No expensive inverse needed.
3. The three columns of R are the x, y and z arrows of the turned body, seen from the world. If you want to know where the gripper points, take the third column.

### Gimbal lock

Hold your arm straight up. Try to describe your direction with compass and tilt: which way are you facing? At exactly *up*, the compass means nothing. With roll, pitch, yaw the same happens at a pitch of 90°: roll and yaw suddenly do the **same** turn, and one freedom is lost. That is **gimbal lock**. So: show Euler angles to people, but never calculate with them.

### Quaternions, without fear

::: story One arrow and one twist
Any turn, however wild, can be done as **one single twist around one single arrow**. (A mathematician called Euler proved it.) A quaternion simply packs that arrow and that twist into four numbers.
:::

```formula
q = ( cos(θ/2),  sin(θ/2)·axis )
```

```python
def quat(axis, deg):                                  # order here: w, x, y, z
    a = np.asarray(axis, float); a /= np.linalg.norm(a)
    h = np.radians(deg) / 2
    return np.r_[np.cos(h), np.sin(h) * a]

def qmul(a, b):                                       # first b, then a
    w1, x1, y1, z1 = a; w2, x2, y2, z2 = b
    return np.array([w1*w2 - x1*x2 - y1*y2 - z1*z2,
                     w1*x2 + x1*w2 + y1*z2 - z1*y2,
                     w1*y2 - x1*z2 + y1*w2 + z1*x2,
                     w1*z2 + x1*y2 - y1*x2 + z1*w2])

def qrot(q, p):                                       # turn a point
    return qmul(qmul(q, np.r_[0, p]), q * [1, -1, -1, -1])[1:]

q = quat([0, 0, 1], 90)
print("quarter turn around z:", np.round(q, 3))
print("(1,0,0) becomes", np.round(qrot(q, [1, 0, 0]), 3) + 0.0)
print("two quarter turns   :", np.round(qmul(q, q), 3) + 0.0)
```
```out
quarter turn around z: [0.707 0.    0.    0.707]
(1,0,0) becomes [0. 1. 0.]
two quarter turns   : [0. 0. 0. 1.]
```

What you must know in practice:

- Length must be 1. After many calculations, divide by the length again.
- `q` and `−q` are the **same** rotation. If you compare quaternions directly you can get nonsense; first turn the sign so that their dot product is positive.
- "No rotation" is `(1, 0, 0, 0)` in the order w, x, y, z.
- To go smoothly from one pose to another use **slerp**: a walk along the shortest arc.

::: warn The most expensive swap in robotics
Some programs write **w first** (w, x, y, z), others **w last** (x, y, z, w). ROS uses w last. MuJoCo uses w first. Isaac Lab used w first until version 2 and changed to **w last with version 3**. Nothing crashes when you mix them up; the robot just turns the wrong way. Always read the documentation, and test with one simple quarter turn.
:::

### How far apart are two rotations?

You need one number: *by how many degrees am I still wrong?*

```python
def angle_between(q1, q2):
    d = min(1.0, abs(np.dot(q1, q2)))                 # abs: q and -q are the same
    return np.degrees(2 * np.arccos(d))

want, have = quat([0, 0, 1], 90), quat([0, 0, 1], 83)
print(f"still {angle_between(want, have):.1f} degrees to go")
print(f"same turn, other sign: {angle_between(want, -want):.1f} degrees")
```
```out
still 7.0 degrees to go
same turn, other sign: 0.0 degrees
```

This is a typical reward or test in robot learning: *placed correctly if closer than 10 mm and 10°*.

::: nv
Neural networks do not like quaternions or Euler angles as output, because of jumps: 359° and 1° are neighbours, but the numbers are far apart. Many modern policies predict the first **two columns of the rotation matrix** (six numbers, called the *6D rotation*) and build the third with a cross product. Now you know why, and how.
:::

::: job
**"Why quaternions and not Euler angles?"** No gimbal lock, only four numbers, cheap to combine, easy to keep valid (divide by the length), and smooth interpolation. Then add the honest part: they are unreadable, have a double cover (q = −q), and there are two orders for w. That last sentence shows that you have worked with them.
:::

::: can
- I can show with a book that the order of turns matters.
- I can read the gripper's direction from the columns of a rotation matrix.
- I can explain gimbal lock with a raised arm.
- I can say what the four numbers of a quaternion mean, and test the order of w.
:::

::: quiz
Q: What does R.T do?
A: It undoes the rotation. For rotation matrices the transpose is the inverse.
Q: In A @ B @ p, which turn happens first?
A: B. Read from right to left.
Q: What is the quaternion for a half turn around x (w first)?
A: (0, 1, 0, 0), because cos 90° = 0 and sin 90° = 1.
Q: Two programs show (0.7, 0, 0, 0.7) and (0, 0, 0.7, 0.7) for the same pose. What probably happened?
A: One writes w first, the other w last.
Q: Why are Euler angles a poor output for a neural network?
A: They jump (359° next to 1°) and lock. Small changes of the pose can mean large changes of the numbers.
:::
