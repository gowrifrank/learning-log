# Inverse kinematics: reach for the cup
> You know where the hand should be. Which angles bring it there? Zero, one, two or endless answers.

::: story Ask your elbow
Touch your nose. Easy! Now tell me: how many degrees is your elbow bent? You have no idea, and still you did it.

Your brain solved the backwards question: from *place* to *angles*. This is **inverse kinematics**, IK. Forward is a recipe: do this, then this, one result. Backwards is a riddle: *what must I do so that this comes out?*
:::

## Why backwards is harder

| | Forward (FK) | Inverse (IK) |
|---|---|---|
| Question | angles → hand | hand → angles |
| Answers | always one | none, one, a few, or endless |
| Method | multiply | triangle, or search |

- **None**: the cup is too far away.
- **Two**: elbow up, or elbow down.
- **Endless**: an arm with 7 joints can move its elbow in a circle while the hand stays.

## The triangle way (analytic IK)

For two sticks, shoulder, elbow and hand make a triangle. We know all three sides: L1, L2 and the distance d to the cup. The **law of cosines** gives the angles.

```python
import numpy as np
L1, L2 = 0.30, 0.25
def fk2(t1, t2):
    return np.array([L1*np.cos(t1) + L2*np.cos(t1+t2), L1*np.sin(t1) + L2*np.sin(t1+t2)])

def ik2(x, y, elbow=+1):
    c2 = (x*x + y*y - L1*L1 - L2*L2) / (2 * L1 * L2)
    if abs(c2) > 1:
        return None                                   # too far or too near
    t2 = elbow * np.arccos(c2)
    t1 = np.arctan2(y, x) - np.arctan2(L2 * np.sin(t2), L1 + L2 * np.cos(t2))
    return t1, t2

cup = (0.35, 0.20)
for name, side in [("elbow on one side ", 1), ("elbow on the other", -1)]:
    a = ik2(*cup, side)
    print(name, np.round(np.degrees(a), 1), "-> hand at", np.round(fk2(*a), 3))
print("too far:", ik2(0.6, 0.3))
```
```out
elbow on one side  [-8.5 86.2] -> hand at [0.35 0.2 ]
elbow on the other [ 68.  -86.2] -> hand at [0.35 0.2 ]
too far: None
```

See the last step: we put the angles back into FK and look whether the hand is really there. **Always check IK with FK.** It costs nothing.

::: warn atan2, not atan
`atan(y/x)` cannot tell north-east from south-west and dies when x is 0. `atan2(y, x)` knows all four quarters. Use it always.
:::

Many industrial arms with 6 joints have a formula like this (it works when the three wrist axes meet in one point). It is exact and takes microseconds. But each arm needs its own formula.

## The search way (numeric IK)

Works for every arm. The idea is a children's game: *warmer, colder.*

1. Where is my hand now? (FK)
2. How far is it from the cup? (error)
3. If I turn each joint **a little**, how does the hand move? (that table is the **Jacobian**, J)
4. Turn the joints so that the error gets smaller. Repeat.

```python
def rot(axis, a):
    x, y, z = axis; K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K

ARM = [((0, 0, .10), (0, 0, 1)), ((0, 0, .10), (0, 1, 0)), ((0, 0, .30), (0, 1, 0)), ((0, 0, .25), (0, 1, 0))]
def hand(q):
    R, p = np.eye(3), np.zeros(3)
    for (where, axis), a in zip(ARM, q):
        p = p + R @ np.array(where); R = R @ rot(axis, a)
    return p + R @ np.array([0, 0, .08])

def jacobian(q, h=1e-6):                              # try each joint a tiny bit
    J = np.zeros((3, len(q)))
    for i in range(len(q)):
        d = np.zeros(len(q)); d[i] = h
        J[:, i] = (hand(q + d) - hand(q - d)) / (2 * h)
    return J

def ik(target, q, steps=50, damping=0.05):
    for i in range(steps):
        error = target - hand(q)
        if np.linalg.norm(error) < 1e-4:
            return q, i
        J = jacobian(q)
        q = q + J.T @ np.linalg.solve(J @ J.T + damping**2 * np.eye(3), error)
    return q, steps

target = np.array([0.30, 0.20, 0.15])
q, n = ik(target, np.array([0.1, 0.5, 0.5, 0.5]))
print("found after", n, "rounds:", np.round(np.degrees(q), 1))
print("hand:", np.round(hand(q), 4), " wanted:", target)
```
```out
found after 15 rounds: [213.7 -68.5 265.3 156.6]
hand: [0.3  0.2  0.15]  wanted: [0.3  0.2  0.15]
```

This recipe has a grand name, **damped least squares** (DLS) or *Levenberg–Marquardt*. The heart is one line:

```formula
Δq = Jᵀ (J Jᵀ + λ² I)⁻¹ · error
```

*Read it aloud: turn those joints that move the hand in the right direction, but not too wildly.* The λ (lambda) is the "not too wildly". Without it the arm goes mad near **singular** poses (next chapter).

::: key
Numeric IK = FK + "which joint helps?" + small steps. It is gradient descent on the distance between hand and goal, with a smarter step.
:::

## Good IK in real life

| Problem | What engineers do |
|---|---|
| Stops in a wrong valley | start from 20 to 1000 different first guesses at once |
| Angles outside the limits | cut them, or add a cost near the limits |
| Hand must also point the right way | error with 6 numbers: 3 for place, 3 for turning |
| Seven joints, endless answers | among all answers prefer a comfortable pose |
| Elbow hits the shelf | add a collision cost; now it is motion planning |
| Jumps between elbow up and down | start from the **last** answer, so the pose changes smoothly |

The seventh joint gives freedom. We can use it with the **null space**: movements of the joints that do not move the hand.

```formula
Δq = J⁺ · error + (I − J⁺J) · (comfortable pose − q)
```

*First do the job. With what is left, get comfortable.* Your elbow does it all day.

::: nv
**cuRobo**, NVIDIA's motion library on the GPU, solves IK from very many first guesses in parallel, with collision checks, in milliseconds. Isaac Sim also has its own IK tools, and Isaac Lab has a *differential IK* controller, the DLS line above for thousands of robots at once.
:::

::: job
**"Analytic or numeric IK?"** Analytic: exact, very fast, all solutions, but only for certain arms. Numeric: works for each arm and takes extra wishes such as limits and obstacles, but it can get stuck and gives one solution. Say what you would do in practice: analytic as a first guess when it exists, numeric to finish with constraints, and always verify with FK.
:::

::: try Two elbows, 10 minutes
With the two cardboard sticks from chapter 2, put the hand on a coin. Now find the second way with the elbow on the other side. Is there a coin position with only one solution? (Yes: when the arm is completely stretched.)
:::

::: can
- I can explain why IK may have zero, two or endless answers.
- I can solve the two-stick arm with a triangle.
- I can explain numeric IK as "warmer, colder".
- I can say what damping is for.
:::

::: quiz
Q: The cup is 60 cm away and L1 + L2 = 55 cm. What should the IK function return?
A: "No solution", in a clear way. Not a random pose.
Q: What does one column of the Jacobian tell you?
A: How the hand moves when that one joint turns a little.
Q: Why start IK from the last solution when following a path?
A: To stay near the same pose. Otherwise the arm may jump to another solution.
Q: What is the null space used for?
A: To move the joints without moving the hand: comfortable poses, avoiding limits or obstacles.
Q: How do you check an IK answer?
A: Put it into FK and compare the hand with the goal; check limits and collisions too.
:::
