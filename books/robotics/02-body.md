# The body: links, joints and hands
> Bones, elbows and fingers. The shape of a robot decides what it can ever do.

::: story Bolt gets an arm
Tara takes two ice-cream sticks and joins them with a paper pin. The first stick is pinned to the shoebox. Now there are two places that can turn: a **shoulder** and an **elbow**.

She moves the shoulder; the whole arm swings. She moves the elbow; only the second stick moves. She puts a pencil at the end and finds that she can touch nearly every place on the paper near the box, but not the places that are too far, and some that are too near.

She has just discovered *links*, *joints*, *degrees of freedom* and *workspace*, without knowing one of the words.
:::

## Links and joints

- A **link** is a stiff piece: a bone. The ice-cream stick.
- A **joint** is a place where two links move against each other: the paper pin.
- A **kinematic chain** is links and joints one after the other, from the base to the hand.

```svg
<svg viewBox="0 0 520 210" width="520" fill="none" stroke-linecap="round"><path d="M30 185H490" stroke="#2c352a" stroke-width="4"/><path d="M90 182v-30" stroke="#59634f" stroke-width="34"/>
<path d="M90 140L210 50L350 95" stroke="#76b900" stroke-width="16"/><path d="M350 95l28 -14M350 95l24 22M378 81l20 6M374 117l20 -4" stroke="#e9efe6" stroke-width="6"/>
<g fill="#0a0c0a" stroke="#ffc53d" stroke-width="5"><circle cx="90" cy="140" r="12"/><circle cx="210" cy="50" r="12"/><circle cx="350" cy="95" r="10"/></g>
<g fill="#e9efe6" font-size="13"><text x="112" y="152">joint 1 (shoulder)</text><text x="180" y="30">joint 2 (elbow)</text><text x="322" y="75">joint 3 (wrist)</text><text x="128" y="82" transform="rotate(-37 150 90)">link 1</text><text x="262" y="60" transform="rotate(18 270 60)">link 2</text><text x="405" y="108">end effector</text><text x="118" y="176">base</text></g></svg>
```

Two kinds of joints do almost all the work:

| Joint | Moves | Like | Number that describes it |
|---|---|---|---|
| Revolute | turns | elbow, door hinge | an angle |
| Prismatic | slides | drawer, telescope | a length |

A **spherical** joint, like your hip, turns in three ways. Builders usually make it from three revolute joints close together.

## Degrees of freedom

A **degree of freedom** (DOF) is one independent way to move. Count the numbers you need to describe the pose.

| Thing | DOF | Which |
|---|---|---|
| Train on a rail | 1 | forward and back |
| Chess rook on a board | 2 | left–right, forward–back |
| Car on a parking place | 3 | x, y and which way it points |
| A cup in the air | **6** | x, y, z and three turns: roll, pitch, yaw |

::: key Why six is the magic number
A free object has 6 degrees of freedom. So an arm needs **at least 6 joints** to put its hand at any place *and* point it in any direction. With 7 joints it has one to spare, and it can move the elbow out of the way while the hand stays still. Your own arm has 7.
:::

Try it: put your palm flat on the table and keep it there. You can still swing your elbow. That is your seventh joint, and engineers call it **redundancy**.

## Families of robots

| Family | Body | Best at | Weak at |
|---|---|---|---|
| Arm (manipulator) | 6 or 7 turning joints | reaching anywhere in a ball around it | cannot travel |
| SCARA | 4 joints, moves flat and down | very fast pick and place | cannot tilt |
| Gantry | 3 slides, like a crane | large, exact work areas | big frame |
| Delta | 3 thin arms from above | the fastest small-part picking | small area, small loads |
| Mobile robot (AMR) | wheels | carrying things far | stairs |
| Quadruped | 4 legs | rough ground | hands are missing |
| Humanoid | 2 legs, 2 arms, often 25 to 50 joints | places made for people | balance, cost, difficult control |
| Drone | 4 or more propellers | seeing from above | short flight, small loads |
| Soft robot | rubber and air | gentle contact | hard to measure and control |

::: fun Why humanoids at all?
Wheels are simpler. But stairs, door handles, tools and shelves were made for human bodies. A robot with our shape can use our world without rebuilding it. There is a second reason: people can show it what to do. Billions of hours of human video fit a body that is like ours.
:::

## The hand: end effectors

The thing at the end of the arm is the **end effector**.

| Hand | How it holds | Good for | Problem |
|---|---|---|---|
| Parallel gripper | two flat fingers close | boxes, tools | needs space on both sides |
| Suction cup | sucks air | flat, smooth parcels | holes, dust, cloth |
| Magnet | pulls iron | steel sheets | only magnetic things |
| Soft gripper | bends around | fruit | weak and imprecise |
| Dexterous hand | 3 to 5 fingers, 10 to 24 joints | using tools, turning things in the hand | expensive, hard to control |

::: story The strawberry and the hammer
Tara wants one hand for a strawberry and a hammer. The strawberry needs a soft touch. The hammer needs a strong one. A strong stiff hand with no feeling crushes the strawberry. That is why the best hands do not only hold; they also **feel** (chapter 4).
:::

## Workspace: where can it reach?

The **workspace** is every place the hand can reach. For two sticks of length L1 and L2 it is a ring:

- The farthest reach is `L1 + L2`, the arm stretched.
- The nearest reach is `|L1 − L2|`, the arm folded. If both sticks have the same length, it can reach its own shoulder.

```python
L1, L2 = 0.30, 0.25            # metres
def can_reach(x, y):
    distance = (x*x + y*y) ** 0.5
    return abs(L1 - L2) <= distance <= L1 + L2

for point in [(0.4, 0.2), (0.5, 0.4), (0.02, 0.01)]:
    print(point, "reachable" if can_reach(*point) else "out of reach")
```
```out
(0.4, 0.2) reachable
(0.5, 0.4) out of reach
(0.02, 0.01) out of reach
```

## Reading a robot's data sheet

| Line in the data sheet | Meaning | Example, a 7-joint research arm |
|---|---|---|
| Payload | the heaviest thing it may carry | 3 kg |
| Reach | base to the hand, stretched | 855 mm |
| Repeatability | if it returns to the same place, how far off? | ±0.1 mm |
| Accuracy | if I ask for a new place, how far off? | often much worse than repeatability |
| Joint limits | smallest and largest angle | each joint has its own |
| Ingress protection (IP) | how well it keeps out dust and water | IP40 |

::: warn Repeatable is not accurate
Throw ten darts. All ten land together, but 5 cm left of the middle. You are **repeatable** and not **accurate**. Robots are usually like this. Calibration (chapter 22) moves the group into the middle.
:::

## A robot as a text file

Simulators and planners need the body as data. The oldest common format is **URDF**: links and joints in XML.

```xml
<robot name="bolt">
  <link name="base"/>
  <link name="upper_arm"/>
  <joint name="shoulder" type="revolute">
    <parent link="base"/>
    <child link="upper_arm"/>
    <origin xyz="0 0 0.10" rpy="0 0 0"/>      <!-- where the joint sits -->
    <axis xyz="0 1 0"/>                       <!-- turns around y -->
    <limit lower="-1.57" upper="1.57" effort="10" velocity="2.0"/>
  </joint>
</robot>
```

Read it as a sentence: *the shoulder joins the upper arm to the base, 10 cm above it, turns around the y axis, between −90° and +90°.*

::: nv
Isaac Sim imports URDF, MJCF (the format of the simulator MuJoCo) and CAD files and turns them into **OpenUSD**, the scene format of chapter 38. Robots in USD keep the same ideas: rigid bodies are links, joints join them, and the whole chain is called an **articulation**.
:::

::: try Build it, 15 minutes
Two strips of cardboard, two paper pins, one shoebox. Mark every place the end can touch. You have drawn the workspace. Now shorten the second strip and draw again. What happened to the hole in the middle?
:::

::: can
- I can show link, joint, end effector and base on any robot picture.
- I can count degrees of freedom and explain why 6 is needed and 7 is nice.
- I can pick a robot family and a gripper for a job and give a reason.
- I can explain repeatable and accurate with darts.
:::

::: quiz
Q: How many DOF does a door have? And a drawer?
A: One each. The door is a revolute joint, the drawer is prismatic.
Q: An arm has 5 joints. What can it not do in general?
A: It cannot reach every position with every orientation. One of the six degrees of freedom is missing, so some directions of the hand are impossible.
Q: L1 = 40 cm and L2 = 10 cm. What is the nearest place the hand can reach?
A: 30 cm from the shoulder, |40 − 10|.
Q: Which gripper would you choose for flat cardboard boxes stacked close together, and why?
A: Suction from above. There is no space for fingers between the boxes.
Q: Why does the elbow of a 7-joint arm matter in a crowded shelf?
A: The hand can stay in place while the elbow moves around obstacles.
:::
