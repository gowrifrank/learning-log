# Forward kinematics: where is my hand?
> You know the angles. Where does the hand end up? A chain of small turns and moves.

::: story Eyes closed, arm out
Close your eyes. Bend your elbow to a right angle and lift your shoulder a little. Where is your hand? You know it, without looking. Your brain knows how long your bones are and feels the angles.

Bolt can do that too. Angles in, hand position out. It is called **forward kinematics**, FK for short, and it always has exactly **one** answer.
:::

## Two sticks on a table

Shoulder angle θ1, elbow angle θ2 (measured from the first stick), lengths L1 and L2.

```svg
<svg viewBox="0 0 460 220" width="460" fill="none" stroke-linecap="round"><path d="M40 190H430M50 205V20" stroke="#3b4637" stroke-width="2"/><path d="M50 190L200 100L330 70" stroke="#76b900" stroke-width="12"/><path d="M200 100L300 40" stroke="#59634f" stroke-width="2" stroke-dasharray="5 6"/>
<path d="M98 190A48 48 0 0 0 91 165" stroke="#ffc53d" stroke-width="3"/><path d="M243 74A50 50 0 0 1 249 89" stroke="#ffc53d" stroke-width="3"/><g fill="#0a0c0a" stroke="#ffc53d" stroke-width="4"><circle cx="50" cy="190" r="9"/><circle cx="200" cy="100" r="9"/></g><circle cx="330" cy="70" r="8" fill="#38d5e8"/>
<g fill="#e9efe6" font-size="14"><text x="104" y="182">θ1</text><text x="254" y="80">θ2</text><text x="104" y="134">L1</text><text x="258" y="108">L2</text><text x="342" y="66">hand (x, y)</text><text x="418" y="208">x</text><text x="58" y="28">y</text></g></svg>
```

Walk along the arm: first stick in direction θ1, then second stick in direction θ1 + θ2.

```formula
x = L1·cos(θ1) + L2·cos(θ1 + θ2)
y = L1·sin(θ1) + L2·sin(θ1 + θ2)
```

*Read it aloud: the elbow's place, plus the way from the elbow to the hand.* The angles **add up**, because turning the shoulder also turns everything behind it.

```python
import numpy as np
L1, L2 = 0.30, 0.25
def fk2(t1, t2):
    elbow = np.array([L1 * np.cos(t1), L1 * np.sin(t1)])
    hand = elbow + np.array([L2 * np.cos(t1 + t2), L2 * np.sin(t1 + t2)])
    return elbow, hand

for a, b in [(0, 0), (90, 0), (0, 90), (45, 45)]:
    e, h = fk2(np.radians(a), np.radians(b))
    print(f"shoulder {a:>2}, elbow {b:>2}: elbow {np.round(e, 3) + 0.0}  hand {np.round(h, 3) + 0.0}")
```
```out
shoulder  0, elbow  0: elbow [0.3 0. ]  hand [0.55 0.  ]
shoulder 90, elbow  0: elbow [0.  0.3]  hand [0.   0.55]
shoulder  0, elbow 90: elbow [0.3 0. ]  hand [0.3  0.25]
shoulder 45, elbow 45: elbow [0.212 0.212]  hand [0.212 0.462]
```

::: try Check it with paper, 10 minutes
Draw two sticks of 30 and 25 mm at 45° and 45°. Measure the end with a ruler. Compare it with the last line. If your ruler agrees with your program, you understand something that many people only read about.
:::

## Any arm: multiply the transforms

For a real arm in space we use the dominoes of chapter 8. Each joint gives one transform: *go to where the joint sits, then turn by the angle.* Multiply them from the base to the hand:

```formula
base_T_hand = T1(q1) · T2(q2) · … · T7(q7)
```

```python
def rot(axis, a):
    """Turn by angle a around an axis (Rodrigues' formula)."""
    x, y, z = axis
    K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K

def T(R=np.eye(3), t=(0, 0, 0)):
    M = np.eye(4); M[:3, :3] = R; M[:3, 3] = t
    return M

# (where the joint sits, seen from the joint before; the axis that it turns around)
ARM = [((0, 0, 0.10), (0, 0, 1)),            # waist: turns left and right
       ((0, 0, 0.10), (0, 1, 0)),            # shoulder: forward and back
       ((0, 0, 0.30), (0, 1, 0)),            # elbow
       ((0, 0, 0.25), (0, 1, 0))]            # wrist
TOOL = (0, 0, 0.08)                          # from the wrist to between the fingers

def fk(q):
    M = T()
    for (where, axis), angle in zip(ARM, q):
        M = M @ T(t=where) @ T(R=rot(axis, angle))
    return M @ T(t=TOOL)

print("straight up :", np.round(fk([0, 0, 0, 0])[:3, 3], 3) + 0.0)
q = np.radians([90, 30, 60, 90])
hand = fk(q)
print("bent        :", np.round(hand[:3, 3], 3) + 0.0)
print("points along:", np.round(hand[:3, 2], 3) + 0.0, " (third column)")
```
```out
straight up : [0.   0.   0.83]
bent        : [0.   0.4  0.38]
points along: [ 0.  0. -1.]  (third column)
```

The hand points along (0, 0, −1): straight down, ready to pick something from the table. You read that from the third column of the rotation part, just as chapter 7 promised.

::: key
FK is a **for loop over the joints**: go to the joint, turn, go to the next, turn. Eight lines. Every robot library does this, only faster.
:::

## Other ways to describe an arm

Old books use **Denavit–Hartenberg (DH) parameters**: four numbers for each joint. They save paper and cause headaches, because there are two versions. Today a URDF or USD file stores the full transform for each joint, as we did. A modern, elegant way is the **product of exponentials** with *screws*; the book *Modern Robotics* by Lynch and Park, free on the authors' website, teaches it.

## A thousand arms at once

In robot learning you need FK for thousands of robots, thousands of times. So we write it for a whole table of joint angles:

```python
def fk_batch(Q):                              # Q: (robots, joints)
    n = len(Q)
    M = np.tile(np.eye(4), (n, 1, 1))
    for j, (where, axis) in enumerate(ARM):
        x, y, z = axis
        K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
        a = Q[:, j][:, None, None]
        S = np.tile(np.eye(4), (n, 1, 1))
        S[:, :3, :3] = np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * (K @ K)
        S[:, :3, 3] = where
        M = M @ S
    return M[:, :3, 3] + M[:, :3, 2] * TOOL[2]

Q = np.random.default_rng(0).uniform(-1.5, 1.5, (4096, 4)); Q[0] = q
P = fk_batch(Q)
print(P.shape, "same as before:", np.allclose(P[0], hand[:3, 3]))
print(f"highest hand of 4096 random poses: {P[:, 2].max():.3f} m")
```
```out
(4096, 3) same as before: True
highest hand of 4096 random poses: 0.829 m
```

The loop runs over the 4 joints, not over the 4,096 robots. On a GPU this shape makes it possible to calculate millions of poses in a second. NVIDIA's **cuRobo** does exactly this.

::: warn Three classic FK bugs
1. Degrees instead of radians. The arm looks random.
2. The zero pose of the real robot is not the zero pose of the model. All angles are right, all places are wrong.
3. The tool was changed, but not in the program. Everything is off by the length of the new gripper.
:::

::: key Words that experts use
- **Workspace:** all places that the hand can reach. **Dexterous workspace:** the smaller part of it that the hand can reach *in every direction*. When you place a robot in a room, the second one counts.
:::

::: job
**"Write FK for a planar arm with n joints."** Keep a running angle and a running position; for each joint add the angle, then add `L·cos, L·sin`. O(n) time. Mention how you test it: all zero gives a straight arm; moving one joint by a small amount moves the hand by the lever times the angle.
:::

::: can
- I can calculate the hand of a two-stick arm on paper.
- I can write FK for any arm as a loop.
- I can say where the hand points by looking at one column.
- I can list the three classic bugs.
:::

::: quiz
Q: Why do we add θ1 + θ2 for the second stick?
A: The elbow angle is measured from the first stick, and the first stick was already turned by θ1.
Q: How many answers does FK have for given angles?
A: Exactly one.
Q: What do you test first in a new FK function?
A: The zero pose, and then one joint at a time with 90 degrees, compared with a drawing.
Q: Which part of base_T_hand is the position?
A: The first three numbers of the last column.
Q: Why does the batch version loop over joints and not over robots?
A: There are few joints and many robots. One operation on the whole table of robots is much faster.
:::
