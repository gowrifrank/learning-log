# The Jacobian: how small turns move the hand
> One table that connects joint speed with hand speed, and hand force with motor torque.

::: story The puppet
Tara has a puppet with four strings. She pulls string 1 by a centimetre: the hand goes up. String 2: the hand goes forward. String 3: both. String 4: nothing happens.

She writes a table: *string → how the hand moves.* With it she can answer two questions. "If I pull these strings, where does the hand go?" And also: "The hand should go **there**. Which strings do I pull?"

That table is the **Jacobian**. Strings are joints.
:::

## The table

```formula
v_hand = J(q) · q̇
```

*Read it aloud: hand speed = table × joint speeds.* The dot over q means "speed of". J has one **column for each joint** and one **row for each direction**. And note the (q): the table changes when the arm moves. The same string does something else in another pose.

For two sticks we can write it down. Column 1 is what the shoulder does, column 2 is what the elbow does:

```python
import numpy as np
L1, L2 = 0.30, 0.25
def J2(t1, t2):
    s1, c1, s12, c12 = np.sin(t1), np.cos(t1), np.sin(t1 + t2), np.cos(t1 + t2)
    return np.array([[-L1*s1 - L2*s12, -L2*s12],
                     [ L1*c1 + L2*c12,  L2*c12]])

q = np.radians([30, 60])
J = J2(*q)
print(np.round(J, 3) + 0.0)
print("shoulder at 1 rad/s moves the hand with", np.round(J @ [1, 0], 3), "m/s")
print("elbow    at 1 rad/s moves the hand with", np.round(J @ [0, 1], 3) + 0.0, "m/s")
print("to go 0.1 m/s in x, the joints need", np.round(np.linalg.solve(J, [0.1, 0]), 3), "rad/s")
```
```out
[[-0.4  -0.25]
 [ 0.26  0.  ]]
shoulder at 1 rad/s moves the hand with [-0.4   0.26] m/s
elbow    at 1 rad/s moves the hand with [-0.25  0.  ] m/s
to go 0.1 m/s in x, the joints need [ 0.  -0.4] rad/s
```

There is a beautiful geometric rule for a turning joint, true for each arm:

```formula
column = axis × (hand − joint)
```

*A joint moves the hand at a right angle to the line from joint to hand; the longer the line, the faster.* The cross product of chapter 6 again.

## Singularities: when a direction disappears

Stretch your arm completely forward. Now move your hand 1 cm **further away** without moving your body. Impossible! In this pose one direction is gone. That is a **singularity**.

Close to it, the maths asks for crazy speeds:

```python
for elbow in (90, 30, 10, 3, 1):
    J = J2(0.0, np.radians(elbow))
    speeds = np.linalg.solve(J, [0.1, 0.0])           # pull the hand back 0.1 m/s... in x
    print(f"elbow {elbow:>2} deg: determinant {np.linalg.det(J):.4f}, joints need {np.abs(speeds).max():6.1f} rad/s")
```
```out
elbow 90 deg: determinant 0.0750, joints need    0.4 rad/s
elbow 30 deg: determinant 0.0375, joints need    1.4 rad/s
elbow 10 deg: determinant 0.0130, joints need    4.2 rad/s
elbow  3 deg: determinant 0.0039, joints need   14.0 rad/s
elbow  1 deg: determinant 0.0013, joints need   42.0 rad/s
```

The determinant tells how "alive" the table is. Near zero: danger. With an almost straight elbow, a slow movement of the hand needs an impossible speed in the joints. Real robots stop with an error; badly programmed ones jump.

Cures: plan paths that keep away; use **damping** (chapter 12); allow the hand to be a little wrong; use the seventh joint.

::: key
Singular = the arm lost a direction. It is not a software bug. It is geometry. The software must expect it.
:::

## The same table for forces

Now a small miracle. The same table, laid on its side (transposed), connects **force at the hand** with **torque in the joints**:

```formula
τ = Jᵀ · F
```

*To push with force F at the hand, give each joint this torque.* Why? Because energy cannot appear from nothing: joint torque × joint speed must be equal to hand force × hand speed.

```python
q = np.radians([30, 60])
F = np.array([0.0, 10.0])                             # push up with 10 newtons
print("push up 10 N    :", np.round(J2(*q).T @ F, 2) + 0.0, "N·m")
q_straight = np.radians([90, 0])                      # the arm points straight up
print("same, arm upright:", np.round(J2(*q_straight).T @ F, 2) + 0.0, "N·m")
```
```out
push up 10 N    : [2.6 0. ] N·m
same, arm upright: [0. 0.] N·m
```

With the arm upright, pushing up costs the motors **nothing**. The bones carry the load. That is why weightlifters lock their elbows, and why you carry a heavy box with straight arms. The singular pose is bad for moving, but wonderful for carrying.

This line gives us two big things:

- **Feel without a sensor**: measure the motor torques, turn the formula around, get the force at the hand.
- **Soft control**: "behave like a spring at the hand" becomes torque in the joints (chapter 16).

## The whole hand: six rows

The full Jacobian has six rows: three for speed, three for turning speed. For a 7-joint arm the table is 6 × 7. More columns than rows: the arm has one spare freedom. Its **null space** is the elbow swing that leaves the hand still.

```python
def rot(axis, a):
    x, y, z = axis; K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K
# a toy 7-joint arm, axes taking turns: z y z y z y z
ARM7 = [((0, 0, .15), (0,0,1)), ((0, 0, .15), (0,1,0)), ((0, 0, .15), (0,0,1)), ((0, 0, .15), (0,1,0)),
        ((0, 0, .15), (0,0,1)), ((0, 0, .15), (0,1,0)), ((0, 0, .10), (0,0,1))]
def jac6(q):
    R, p, joints = np.eye(3), np.zeros(3), []
    for (where, axis), a in zip(ARM7, q):
        p = p + R @ np.array(where)
        joints.append((p, R @ np.array(axis, float)))
        R = R @ rot(axis, a)
    hand = p + R @ np.array([0, 0, .1])
    return np.array([np.r_[np.cross(ax, hand - at), ax] for at, ax in joints]).T

J = jac6(np.radians([10, 40, 0, -80, 20, 60, 0]))
_, sizes, Vt = np.linalg.svd(J)
free = Vt[-1]                                         # the joint speeds that do nothing at the hand
print("table:", J.shape, " strengths:", np.round(sizes, 2))
print("spare movement:", np.round(free, 2))
print("hand speed from it:", np.round(np.abs(J @ free).max(), 9))
```
```out
table: (6, 7)  strengths: [1.87 1.76 1.02 0.3  0.19 0.16]
spare movement: [-0.76  0.    0.   -0.    0.32 -0.17  0.53]
hand speed from it: 0.0
```

The **singular values** ("strengths") say how easily the hand moves in its best and worst direction. If the smallest one goes to zero, you have a singularity. The function `svd` that found them is one of the most useful tools in all of engineering.

::: nv
In Isaac Lab you can ask an articulation for its Jacobians: one table for each robot, a tensor of shape (robots, bodies, 6, joints). From there, operational-space control and differential IK for thousands of robots are a few lines.
:::

::: job
Three questions come again and again. *What is a singularity?* (rank loss, a direction is gone, joint speeds explode.) *How do you deal with it?* (plan around, damping, redundancy.) *How do you get joint torques for a wanted force?* (Jᵀ F, from the conservation of power.) Learn to answer each in twenty seconds.
:::

::: can
- I can explain the Jacobian with puppet strings.
- I can say what a column and a row mean.
- I can explain a singularity with my own stretched arm.
- I can use Jᵀ F and explain why a straight arm carries well.
:::

::: quiz
Q: What size does the Jacobian of a 6-joint arm have for place and turning?
A: 6 × 6.
Q: Two axes of the wrist line up. What happens?
A: A wrist singularity. Two joints do the same thing and one direction of turning is lost.
Q: Why is the determinant useful only for square tables, and what do we use otherwise?
A: Non-square tables have no determinant. We look at the smallest singular value.
Q: At the hand you want 20 N forward. How do you find motor torques?
A: τ = Jᵀ F, plus the torque that holds the arm against gravity.
Q: Why can a 7-joint arm move its elbow and keep the hand still?
A: Its Jacobian has a null space: joint speeds that give zero speed at the hand.
:::
