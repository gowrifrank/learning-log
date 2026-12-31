# Frames: "left of what?"
> Every number has a home. Lose the home and the robot reaches for the wrong place.

::: story The phone call
Tara calls grandfather: "The chocolate is 30 centimetres to the left!"

"Left of what?" he asks. "Left of you? Left of the fridge? And which way are you facing?"

Tara laughs. A number without a *left of what* is only noise. Grandfather draws three little crosses on a paper: one on the **door**, one on the **table**, one on **Tara**. "These are *frames*. Always tell me which cross you measured from."
:::

## A frame is a cross with a name

A **frame** (coordinate frame) has a place (where is zero?) and a direction (where do x, y, z point?). A robot has dozens:

```layers
world | a fixed corner of the room
base | the foot of the robot
link 1 … link 7 | one on each bone
hand or tool | between the fingers
camera | behind the lens
cup | on the thing we want
```

The camera sees the cup. It says: *the cup is 60 cm in front of me*. The arm needs: *where is it from my base?* Translating from one frame to another is the most common calculation in robotics. Industry calls it the **transform**.

## One transform = turn, then move

```formula
p_base = R · p_camera + t
```

*Read it aloud: turn the arrow so that it speaks the language of the base, then add where the camera is.*

- **R**: how the camera is turned, seen from the base.
- **t**: where the camera is, seen from the base.

Because R and t always travel together, we pack them into one 4 × 4 table, the **homogeneous transform**:

```formula
T = [ R  t ]
    [ 0  1 ]
```

A point gets a 1 at the end, `(x, y, z, 1)`, and then everything is one multiplication.

```python
import numpy as np
def Rz(d): c, s = np.cos(np.radians(d)), np.sin(np.radians(d)); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def make(R, t):
    T = np.eye(4); T[:3, :3] = R; T[:3, 3] = t
    return T
def apply(T, p): return (T @ np.r_[p, 1.0])[:3]

# The camera hangs 0.5 m in front of the base and 0.8 m up, turned a quarter to the left.
base_T_cam = make(Rz(90), [0.5, 0.0, 0.8])
cup_in_cam = np.array([0.6, 0.1, -0.7])
print("cup seen from the base:", np.round(apply(base_T_cam, cup_in_cam), 3))
```
```out
cup seen from the base: [0.4 0.6 0.1]
```

## A way of writing that prevents mistakes

Write `A_T_B` for "frame B seen from frame A". It turns points from B into A. Then transforms join like dominoes; the inner names must match:

```formula
base_T_cup = base_T_hand · hand_T_cam · cam_T_cup
```

*hand next to hand, cam next to cam.* If the neighbours are different, the line is wrong. You see the mistake without running anything. Many senior engineers insist on this style, because wrong frames are the number one bug in robots.

Going back is the inverse. For transforms it is cheap: turn back, and move back.

```python
def inverse(T):
    R, t = T[:3, :3], T[:3, 3]
    return make(R.T, -R.T @ t)

base_T_hand = make(Rz(30), [0.4, 0.2, 0.5])
hand_T_cam  = make(np.eye(3), [0.0, 0.0, 0.05])       # the camera sits 5 cm above the hand
cam_T_cup   = make(Rz(-10), [0.02, -0.03, 0.40])
base_T_cup = base_T_hand @ hand_T_cam @ cam_T_cup
print("cup from the base:", np.round(base_T_cup[:3, 3], 3))

cup_T_base = inverse(base_T_cup)
print("there and back is nothing:", np.allclose(cup_T_base @ base_T_cup, np.eye(4)))
```
```out
cup from the base: [0.432 0.184 0.95 ]
there and back is nothing: True
```

::: key
**T = turn and move. A_T_B: B seen from A. Dominoes: neighbours must match. The inverse swaps the letters.** With these four sentences you can solve almost every frame puzzle.
:::

## The tree of frames

In a robot the frames hang together like a family tree. Each frame has exactly one parent.

```tree
world base cup shoulder camera _ _ | world
```

To get from *camera* to *cup* you walk up the tree to the common ancestor and down again. ROS 2 has a library that does this for you, **tf2**, and it also remembers the past: *where was the cup, seen from the base, 0.1 seconds ago?* That question matters, because camera pictures are always old.

::: warn Moving frames and old pictures
The robot turns with 60° per second. The picture is 50 ms old. If you use **today's** arm pose with **yesterday's** picture you are wrong by 3°, at 1 metre that is 5 cm. Always use the transform from the moment when the picture was taken.
:::

```python
turn_rate, delay, distance = 60, 0.050, 1.0
angle = turn_rate * delay
print(f"{angle:.0f} degrees off = {100 * distance * np.tan(np.radians(angle)):.1f} cm at {distance} m")
```
```out
3 degrees off = 5.2 cm at 1.0 m
```

## Hand-eye calibration in one picture

The camera is screwed to the hand. Where exactly? A ruler gives centimetres; we need tenths of millimetres. The trick: move the arm to 15 or more different poses and look at the same printed chessboard each time. The board did not move, so there is only one camera position that fits all pictures. The computer searches for it. The puzzle is famous under the name **AX = XB**.

::: nv
In OpenUSD every object, a *prim*, carries its own transform relative to its parent, so a USD stage **is** a tree of frames. When a robot in Isaac Sim holds a cup in the wrong place, first ask: is this transform local (from the parent) or world? Isaac ROS has a package for camera calibration and publishes frames through tf2 like every ROS robot.
:::

::: job
A classic whiteboard task: *"The camera sees an object. Write the code that gives the grasp pose in the base frame."* Draw the tree first. Name the transforms in the A_T_B way. Say that you use the time stamp of the picture. Say how you would test it: put the hand on a known point and compare. Many candidates write correct maths; few talk about time and testing.
:::

::: try Frames with sticky notes, 15 minutes
Stick three notes on a table: *world*, *robot* (turned by 90°), *cup*. Measure the cup from the robot's note. Calculate where it is from the world note. Check with the ruler. Then turn the robot note and do it again.
:::

::: can
- I can say "left of what?" whenever I see a number.
- I can explain p_base = R·p_cam + t with my hands.
- I can chain transforms like dominoes and invert one.
- I can explain why the time of a picture matters.
:::

::: quiz
Q: What does base_T_cam do to a point?
A: It takes a point measured from the camera and gives the same point measured from the base.
Q: Is hand_T_cam · base_T_hand a valid chain?
A: No. The neighbours are cam and base; they do not match. Correct is base_T_hand · hand_T_cam.
Q: You know world_T_robot and world_T_cup. How do you get robot_T_cup?
A: inverse(world_T_robot) · world_T_cup, because robot_T_world · world_T_cup.
Q: What is a tf tree?
A: All frames of a robot, each with one parent, so that there is exactly one way between two frames.
Q: The robot misses the cup by 4 cm only while it is moving. First suspicion?
A: Time. The transform used is not from the moment when the picture was taken.
:::
