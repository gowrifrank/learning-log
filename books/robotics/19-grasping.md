# Grasping: the difficult art of holding
> A baby needs a year to learn it. Robots have needed sixty, and they are not finished.

::: story The egg and the hammer
Tara puts an egg and a hammer on the table. "Pick up both, Bolt!"

The hammer slips. More force! It holds. Now the egg... *crack*.

"How did you know how hard to press?" Bolt would ask. Tara thinks. "I feel it when something begins to slide. Then I press a little more. Only a little."
:::

## Friction is your friend

Press two things together with force N. They resist sliding with a force up to μ·N. μ (say "mew") is the **friction number**: ice about 0.05, wood on wood about 0.4, rubber on wood about 0.8.

```formula
sliding begins when   sideways force > μ · pressing force
```

Two fingers hold an object of mass m. Each finger gives friction, so together 2·μ·N must carry m·g:

```python
import numpy as np
def press(mass, mu, up=0.0, safety=2.0):
    return safety * mass * (9.81 + up) / (2 * mu)
for name, mass, mu in (("wooden spoon", .10, .5), ("wet glass", .30, .2), ("hammer", .60, .6)):
    print(f"{name:13s}: hold {press(mass, mu):5.1f} N, lift with 5 m/s²: {press(mass, mu, 5):5.1f} N")
```
```out
wooden spoon : hold   2.0 N, lift with 5 m/s²:   3.0 N
wet glass    : hold  14.7 N, lift with 5 m/s²:  22.2 N
hammer       : hold   9.8 N, lift with 5 m/s²:  14.8 N
```

A light wet glass needs more force than a heavy hammer. And moving fast costs grip. (Both with a safety factor of 2.)

## The friction cone

At a contact the finger can push straight in, and a little to the side. All allowed directions form a **cone** around the straight direction. Half its opening is `atan(μ)`.

```python
for mu in (0.2, 0.5, 1.0):
    print(f"μ = {mu}: the push may lean up to {np.degrees(np.arctan(mu)):.0f} degrees")
```
```out
μ = 0.2: the push may lean up to 11 degrees
μ = 0.5: the push may lean up to 27 degrees
μ = 1.0: the push may lean up to 45 degrees
```

For two fingers there is a beautiful simple test: draw the line from finger to finger. **If the line lies inside both cones, the grasp holds.** This is an *antipodal grasp*, and most grasp planners for parallel grippers search for exactly this.

```python
def antipodal(p1, n1, p2, n2, mu):
    """p: contact points, n: directions that point INTO the object."""
    line = (p2 - p1) / np.linalg.norm(p2 - p1)
    limit = np.cos(np.arctan(mu))
    return line @ n1 >= limit and -line @ n2 >= limit

L, R = np.array([-.02, 0.]), np.array([.02, 0.])
print("flat sides, opposite    :", antipodal(L, np.array([1., 0]), R, np.array([-1., 0]), .5))
tilt = np.radians(35)
print("sides lean by 35 degrees:", antipodal(L, np.array([np.cos(tilt), np.sin(tilt)]), R, np.array([-np.cos(tilt), np.sin(tilt)]), .5))
```
```out
flat sides, opposite    : True
sides lean by 35 degrees: False
```

**Force closure** is the general word: the contacts can resist a push from *every* direction. Two fingers with soft pads do it for most things, three fingers for almost all.

## The steps of a pick

```flow
See | where is it, how is it turned?
Choose | which grasp? can the arm reach it, is there space for the fingers?
Pre-grasp | 10 cm above, open hand
Approach | straight and slow, ready to feel contact
Close | until force or width says "enough"
Test | lift 2 cm: is it still there?
Go | carry, and keep feeling
```

Most failures happen in *Approach* and *Close*: one finger touches first and pushes the object away. So good robots move slowly in the last centimetre, and are soft (chapter 16).

::: key
**Width tells the truth.** After closing, ask how far the fingers are apart. Fully closed: nothing there. As wide as the spoon: we have it. Something between: we hold a corner. It is the cheapest sensor in the world.
:::

## Placing is harder than picking

Everyone talks about picking. But when you place, the object must stand exactly, not fall, not push its neighbours, and the fingers must get out again.

- Lower until you **feel** the ground, not until the number says so.
- Open **slowly** and evenly. A finger that leaves first gives a push.
- Move the hand away **straight**, before you turn it.
- Look again. Is it where you wanted?

## Hands: more fingers, more trouble

| Hand | Good | Difficult |
|---|---|---|
| Suction cup | boxes, glass, very fast | holes, dust, fabric |
| Two fingers | almost all simple things, robust | cannot turn an object inside the hand |
| Three to five fingers | tools, bottles, turning things | 10 to 20 motors, control, price |

**In-hand manipulation**, turning a pen between your fingers, is one of the great open problems. The best results today come from reinforcement learning in simulation with thousands of different hands and objects.

## How do robots choose a grasp today?

1. **Known object**: store good grasps in its own frame, find its pose, transform (chapter 8).
2. **Unknown object, geometry**: take a point cloud, test many finger placements with the antipodal rule.
3. **Learned**: a network looks at the point cloud and proposes hundreds of grasps with a score.
4. **End to end**: a policy looks at the picture and moves; nobody ever says the word "grasp".

::: nv
**GraspGen** and its successor for ROS, *GraspGenX*, are NVIDIA networks of type 3, trained on very many simulated grasps. **FoundationPose** finds the pose of an object from its 3D model or a few pictures (type 1). In Isaac Sim, a simulated gripper needs attention: friction material on the finger pads, enough grip force, a small time step, and collision shapes that match the real pads.
:::

::: warn Simulated grasping lies easily
In simulation, objects can shake, slip slowly or fly out of the fingers. Often the reason is not the robot, but the contact settings: a bad mass ratio, too few solver iterations, or collision shapes that are too coarse. And the other way round: a grasp that "holds" only because μ = 1.0 was set will drop everything in the real world. Test with several friction numbers.
:::

::: job
**"Design a system that empties a box full of mixed objects."** Suggested order: objects and rate per hour → gripper choice (suction plus two fingers) → camera above, depth → propose grasps, filter by reach and collision with the box → approach softly → check by width, vacuum pressure or weight → what if it fails (shake the box, try another grasp, call a human after three times) → how you measure success. The part about failure makes you look senior.
:::

::: can
- I can calculate the grip force for a glass.
- I can explain the friction cone and an antipodal grasp.
- I can tell the seven steps of a pick.
- I can say why placing is harder.
:::

::: quiz
Q: μ = 0.5, mass 0.2 kg, two fingers, no safety factor. Smallest grip force?
A: 0.2 × 9.81 / (2 × 0.5) = about 2 N.
Q: Why does a quick lift need more grip?
A: The friction must carry the weight and also accelerate the object.
Q: What does force closure mean?
A: The contacts can resist pushes and twists from any direction.
Q: After closing, the finger width is zero. What happened?
A: The robot missed. There is nothing between the fingers.
Q: Give two reasons why a simulated apple slips out of the gripper though the real one does not.
A: Wrong friction or collision shapes; too few solver iterations, a too large time step or too weak grip force.
:::
