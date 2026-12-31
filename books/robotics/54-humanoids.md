# Humanoids: a body for a world made for people
> Two legs, two arms, one waist, cameras in the head. Why it is so hard, how it is built, and how it learns.

::: story The new housemate
Tara draws Bolt with arms and legs. "Bolt can use *our* things now. The stairs. The broom. The kettle."

"Fill the kettle," says grandfather, "and tell me everything that happens."

She takes it to the tap. "My arm lifts it. My other arm pulls on the tap. It gets heavier. I lean back a little. I did not even notice that!"

"Your legs noticed," says grandfather. "While your hands work, the whole body keeps you standing. That is a humanoid: **no part ever works alone**."
:::

## The body in numbers

| Part | Joints | What for |
|---|---|---|
| One leg | 6 | hip 3, knee 1, ankle 2 |
| Waist | 1 to 3 | turning, bending |
| One arm | 4 to 7 | shoulder 3, elbow 1, wrist up to 3 |
| One hand | 1 to 20 and more | from a simple gripper to five fingers |
| Head | 0 to 2 | looking around |

Together from about 23 joints up to more than 40 with hands. Most new electric humanoids weigh 30 to 80 kg and are between 1.3 m and 1.8 m tall. The motors sit close to the body, with a gear of low ratio, so that the joint can **feel** a push and give way (chapter 3).

**Sensors:** a gyro in the hip, an angle and current sensor in each joint, cameras in head and often in the wrists, sometimes laser, force sensors under the feet, touch in the fingers.

**Computers:** usually two worlds. A small, strict one for motors and balance (500 to 1,000 times a second) and a big one with a graphics processor for seeing, language and policies.

## Three brains at three speeds

```layers
Slow thinking, about 1 to 10 times a second | see the room, understand the sentence, choose the next small goal
Fast skill, about 30 to 100 times a second | hand and body targets: reach, grasp, turn, walk there
Balance and motors, 200 to 1,000 times a second | keep upright, follow the targets, stop when touched
```

You find these three floors in nearly every humanoid, with different names. When somebody shows you an architecture, ask: *which box runs how often, and what does the box below do when the box above is late?*

## Hands forward, hips back

Bend forward to a low table. Your bottom goes back. If it does not, you fall on your nose. (Stand with your back and heels against a wall and try to pick up a coin. You cannot!)

A robot must find this by itself. **Whole-body control** does it with a list of wishes in strict order:

1. Keep the centre of mass above the foot.
2. Bring the hand to the target.
3. Look nice.

A lower wish may only use the freedom that the higher wishes leave over. The mathematical tool is the **null space** (chapter 13). Here is a flat humanoid from the side with three joints: ankle, hip, shoulder.

```python
import numpy as np
L = np.array([0.80, 0.50, 0.60])                # leg, upper body, arm in metres
M = np.array([12.0, 20.0, 5.0])                 # their weights in kg
def body(q):                                    # q: ankle, hip, shoulder; 0 = straight up
    a = np.cumsum(q); d = np.c_[np.sin(a), np.cos(a)] * L[:, None]
    ends = np.cumsum(d, axis=0)
    com = (M[:, None] * (ends - d / 2)).sum(0) / M.sum()
    return com[0], ends[-1]                     # centre of mass (x), hand (x, z)
def slope(f, q, e=1e-5):                        # the Jacobian, by small steps
    return np.array([(np.atleast_1d(f(q + e * k)) - np.atleast_1d(f(q - e * k))) / (2 * e) for k in np.eye(3)]).T
def reach(goal, balance):
    q = np.array([0.0, 0.3, 2.4])
    for _ in range(400):
        Jh = slope(lambda q: body(q)[1], q); eh = goal - body(q)[1]
        if balance:
            Jc = slope(lambda q: body(q)[0], q); ec = np.array([0.04 - body(q)[0]])
            Pc = np.linalg.pinv(Jc); N = np.eye(3) - Pc @ Jc            # N = what balance does not need
            A = Jh @ N; S = A.T @ np.linalg.inv(A @ A.T + 1e-4 * np.eye(2))
            dq = Pc @ ec + N @ S @ (eh - Jh @ Pc @ ec)
        else:
            dq = Jh.T @ np.linalg.inv(Jh @ Jh.T + 1e-4 * np.eye(2)) @ eh
        q = q + 0.1 * dq
    return q
goal = np.array([0.70, 0.90])                   # a low table in front
for balance in (False, True):
    q = reach(goal, balance); com, hand = body(q)
    print("with balance   " if balance else "only the hand  ", f"hand error {1000 * np.linalg.norm(hand - goal):4.1f} mm, centre of mass {100 * com:+5.1f} cm,",
          f"hip {100 * L[0] * np.sin(q[0]):+5.1f} cm,", "stands" if -0.08 < com < 0.17 else "FALLS")
```
```out
only the hand   hand error  0.0 mm, centre of mass +17.7 cm, hip +11.7 cm, FALLS
with balance    hand error  0.0 mm, centre of mass  +4.0 cm, hip -14.7 cm, stands
```

Both reach the table. Look at the hip: with the balance wish it moves back, exactly like yours. Nobody programmed "bottom back". It *follows* from the order of the wishes.

Real controllers solve this with a **quadratic program** (QP) hundreds of times a second, with friction cones, torque limits and joint limits as hard walls.

## Learning from people

A humanoid has one treasure that no other robot has: **the world is full of recordings of its body plan**.

```flow
Human moves | motion capture suit, video, VR headset
Retargeting | same movement, other bone lengths
Tracking policy | learns in simulation to follow the movement without falling
Robot | walks, waves, picks up, dances
```

**Retargeting** is translation between bodies. A robot arm is shorter than yours, its shoulder cannot lift as high, and its feet must not go through the floor. The translator keeps what matters (hand on the cup, feet on the floor) and lets the rest go.

**Motion tracking** then trains one policy that can follow *thousands* of movements. This idea became big: a general "follow this movement" skill at the bottom, and any brain on top that says which movement: a person with a VR headset, a video, or a model that understands language.

**Teleoperation** is the third way: a person sees through the robot's eyes and moves its hands. It is slow and tiring, and it gives the best data for hand work (chapter 32).

## Walking while working

*Loco-manipulation* is the long word for carrying a tray through a door. The load changes the weight, the door pushes back, the eyes must look at two things. Three common designs:

| Design | Good | Bad |
|---|---|---|
| Legs and arms separate: a walking policy below, an arm policy above | easy to build and to test | the arm surprises the legs |
| One whole-body policy for all joints, commands from above | natural, strong movements | harder to train, harder to explain |
| Model-based whole-body control with learned wishes on top | clear limits, safe | needs good models and much engineering |

## Falling well

Every humanoid falls. A good one falls *well*: it notices early, turns to a soft side, bends knees and arms, lets the motors go soft, and gets up again. "Get up" is a skill that is trained like walking: throw the robot into random positions, reward "head high".

For people nearby, the falling robot is the danger. Keep a distance of at least its height, use a rope or a frame in the lab, and never put children near it for a photograph. International safety rules for robots that must balance are still being written (look for *ISO 25785*).

::: warn How to read a humanoid video
Ask seven questions: Is it sped up? Is a person steering it? How many tries? Is the object always at the same place? Is there a cut? What happens when somebody pushes the table? Who fills the battery? A good company answers them in the text below the video.
:::

## Where we are, honestly

By the end of 2026 humanoids are built in factories and tested in warehouses and car plants. Market researchers at *Interact Analysis* [reported](https://www.automation.com/article/humanoid-robot-production-surged-tenfold-2025-commercial-deployments-remain-limited) that production grew roughly tenfold in 2025, most of it in China, and that real commercial work grew much more slowly. Research, teaching and shows still take many of the robots. One large maker [said](https://e.vnexpress.net/news/tech/tech-news/humanoid-robots-only-half-as-efficient-as-humans-says-third-largest-global-maker-ubtech-5009929.html) that its robots do only about half as much work as people.

So both sentences are true: *the progress is amazing*, and *a humanoid is not yet a good worker*. The open problems: hands, reliability over a whole shift, battery, safety next to people, and price.

::: nv The humanoid tools in one look
| Need | Tool | Chapter |
|---|---|---|
| Brain that sees, reads and acts | **Isaac GR00T** models | 47 |
| Whole-body skill at the bottom | **GR00T-WholeBodyControl** with *GEAR-SONIC*: one policy that follows human motion; code Apache-2.0, checkpoints for the Unitree G1, first released February 2026 | 47 |
| Training place | Isaac Lab, with humanoid tasks | 43 |
| Recording people | Isaac Capture (VR headsets, gloves) | 49 |
| Computer in the chest | Jetson Thor | 46 |
| Links to cameras, ROS 2 and the reference humanoid workflow | Isaac ROS | 45 |
:::

::: job
**"Design the control system of a humanoid that empties a dishwasher."** Draw the three floors with rates. Say what goes between them (hand poses, body speed, grasp state). Name the watchdogs: what if the vision model is 300 ms late? Then data: how many demonstrations, which variation of dishes. Then tests: 100 loads, count broken plates, falls, and helps by a person. Say what you would *cut* for version 1: wheels in place of legs, a gripper in place of a hand.
:::

::: can
- I can count the joints of a humanoid and draw its three brains.
- I can explain whole-body control with the wall-and-coin experiment.
- I can explain retargeting, motion tracking and teleoperation.
- I can ask seven good questions about a robot video.
:::

::: quiz
Q: You stand with your heels against a wall and cannot pick up a coin. Why?
A: Your hips cannot move back, so your centre of mass would leave the area above your feet.
Q: What does "null space" mean for a humanoid that reaches while balancing?
A: The movements that do not change the balance. The hand may use only those.
Q: Why is retargeting needed?
A: Human and robot have different bone lengths and joint limits. The important contacts are kept, the rest is adapted.
Q: What does the lowest floor do when the vision model is late?
A: It keeps balance and holds or slowly stops the last movement. It must never depend on the slow floor.
Q: Name two reasons why a wheeled robot with two arms may be the better version 1.
A: It does not fall and uses less energy; balance is not a problem, so all effort goes into the hands.
:::
