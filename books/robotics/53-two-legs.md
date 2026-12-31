# Two legs: the art of not falling
> Chapter 21 showed that walking is falling. Now we build the walk, push it, and see it recover.

::: story The broom and the bus
In the bus Tara does not hold on. The bus brakes. Her body goes forward, her toes press hard into the floor. Not enough! Her hips fold. Still not enough! One foot jumps forward. She stands.

"Three levels," says grandfather, who holds on like a sensible person. "First the **ankle**. Then the **hip**. Then the **step**. Every walking robot has the same three."
:::

## Three ways to save yourself

| Push | What the body does | What the robot calculates |
|---|---|---|
| Small | **ankle strategy**: press with toes or heel | move the centre of pressure inside the foot |
| Medium | **hip strategy**: throw the upper body or the arms around | use angular momentum |
| Big | **step strategy**: put a foot somewhere else | capture point → new footprint |

The foot is short, so the ankle can do only little. That is why toddlers, drunk sailors and good robots all step.

## One number that knows if you will fall

Position alone does not tell whether you fall. Speed alone does not either. Together they do. In chapter 21 it was the capture point. Researchers call it the **divergent component of motion**, DCM, and write ξ (say "ksee"):

```formula
ξ = x + ẋ / ω        with  ω = √(g / h)
```

*Where I am, plus where my speed will carry me.* The useful secret: the complicated walking equation splits into two easy ones.

- ξ runs **away** from the foot: `ξ̇ = ω · (ξ − foot)`. This is the falling part.
- the body follows ξ like a dog on a leash: `ẋ = ω · (ξ − x)`. This part is stable all by itself.

So a walking robot has to look after one number only. Keep ξ near your feet, and the body follows.

## Build a walk

We want steps of length L, one each T seconds. During one step the distance between ξ and the foot grows by the factor `e^(ωT)`. For a rhythm that repeats, ξ must start each step a fixed bit in front of the foot:

```formula
b = L / (e^(ωT) − 1)            next foot = ξ − b
```

The second formula is the whole controller. When the foot comes down, look where ξ is and step to `ξ − b`. Let us walk, and push the robot from behind in step 4:

```python
import numpy as np
def walk(T=0.5, L=0.4, h=0.9, push=0.15, steps=8, dt=0.001):
    w = np.sqrt(9.81 / h)
    b = L / (np.exp(w * T) - 1)
    foot, x = 0.0, -L / 2
    v = w * (b + L / 2)                         # the speed that fits this rhythm
    out = []
    for s in range(1, steps + 1):
        if s == 4: v += push                    # somebody pushes from behind
        for _ in range(round(T / dt)):
            v += w * w * (x - foot) * dt        # falling away from the foot
            x += v * dt
        new = x + v / w - b                     # the whole controller
        out.append(new - foot); foot = new
    return out
print("step lengths in cm:", " ".join(f"{100 * l:.0f}" for l in walk()))
```
```out
step lengths in cm: 40 40 40 63 40 40 40 40
```

One long step, and everything is as before. The robot did not *plan* a rescue. The simple rule `ξ − b` contains the rescue.

## Why quick steps are safe steps

The same push, but with different rhythms:

```python
for T in (0.3, 0.4, 0.5, 0.6):
    l = walk(T=T, L=0.8 * T)                    # the same walking speed each time: 0.8 m/s
    print(f"{T:.1f} s per step: normal {100 * l[0]:3.0f} cm, after the push {100 * l[3]:3.0f} cm, extra {100 * (l[3] - l[0]):3.0f} cm")
```
```out
0.3 s per step: normal  24 cm, after the push  36 cm, extra  12 cm
0.4 s per step: normal  32 cm, after the push  49 cm, extra  17 cm
0.5 s per step: normal  40 cm, after the push  63 cm, extra  24 cm
0.6 s per step: normal  48 cm, after the push  81 cm, extra  33 cm
```

A slow stepper needs a giant step, and a leg is only so long. A quick stepper repairs the same push with a small one. Watch people on ice: short, quick steps. Now you can prove why.

::: key The error grows between two steps
Between two footsteps a biped can do little. Errors grow like `e^(ωT)`. **Fast feet beat strong motors.**
:::

## Left and right

We looked from the side. From the front there is a second pendulum: the body swings to the left foot, to the right foot, to the left. Sideways the robot *never* wants to arrive: it must come close to the foot, turn around and go back. If it goes too far over the foot, there is only one escape, crossing the legs, and that ends on the floor. That is why most robots walk with the feet a bit wide, and why pushes from the **side** are the hard test.

## Knees, ankles, feet

- **Bent knees.** Many robots walk with bent knees, like somebody who hides behind a wall. A straight leg is a singular pose (chapter 13): it cannot get longer. Straight legs save energy, but need better control.
- **"Backward knees".** Some two-legged robots seem to have knees that bend the wrong way, like birds. Look at a bird again: what bends backwards is its **ankle**. The knee is hidden in the feathers.
- **Light legs.** Motors sit high at the hip, and rods or belts carry the force down. A heavy foot is slow, and hits hard.
- **Springs.** Tendons store energy of one step for the next. A kangaroo does it best.

::: fun Walking without a motor
In the 1990s engineers built small two-legged toys without any motor or computer that walk down a gentle slope, very naturally. Gravity gives the energy, the shape gives the rhythm. They are called **passive walkers**. The lesson: a good body already does half of the control.
:::

## Planning with ZMP: the classic recipe

Large humanoids of the 2000s used a careful recipe:

```flow
Footprints | where on the floor?
ZMP path | centre of pressure runs through the middle of each foot
Preview control | find the body path that gives this ZMP
Leg IK | joint angles from body and feet
Stabiliser | gyro and force sensors correct small errors
```

It walks beautifully on flat floors, with the rule: *the ZMP must stay inside the foot*. On gravel, or after a push, the plan is worth nothing after half a second. Modern robots plan again and again (MPC, chapter 16) or have a learned controller.

## The learned walk

A typical recipe for learning, as you know it from chapter 31:

| Ingredient | Typical choice |
|---|---|
| Sees | gyro, direction of gravity, joint angles and speeds, last action, the wished speed, a clock for the steps |
| Decides | target angles for the leg joints, 50 times each second |
| Rewards | follow the wished speed, stay upright, feet leave the floor long enough |
| Fines | much torque, shaky actions, sliding feet, feet too close together |
| Troubles in training | pushes, other friction, extra weight, delay, weaker motors |
| The end of a try | the body touches the floor |

Without the reward for *feet in the air*, many policies learn to shuffle: they slide along like a grandfather in slippers. Without the fine for shaky actions, the real motors get hot. Rewards are a contract with a very clever, very lazy lawyer.

::: try Feel ξ in your own body
Stand. Lean forward slowly, stiff like a board, until you *must* step. At this moment ξ left your toes. Now walk slowly toward a wall and stop without an extra step. Which part of your foot presses? Do it again faster. Where does the last step go?
:::

::: nv
Isaac Lab has velocity-tracking tasks for two-legged and humanoid robots on flat and rough ground: the robot gets a wished speed and direction and learns to follow. Read the reward list of one of them and find every line of the table above. In **Newton** and **PhysX** (chapter 42) the contact of the foot is the part that you should check first when a policy walks in simulation and trips in reality.
:::

::: job
**"A biped walks well in simulation. The real one falls after three steps. What do you check?"** Order matters: (1) sensors, does the gyro axis point the same way? (2) joint order, signs and zero positions; (3) delay from sensor to motor, compared with training; (4) real torque against wished torque, on a stand; (5) foot contact and friction; (6) only then the policy. Hang the robot on a rope and compare the recorded joint curves of simulation and reality step by step.
:::

::: can
- I can show the ankle, hip and step strategy with my own body.
- I can write the walking controller `foot = ξ − b` and say what each letter means.
- I can explain why short, quick steps are safer.
- I can name six rewards or fines of a learned walk and what happens without them.
:::

::: quiz
Q: What does ξ (the capture point, DCM) tell that the position alone does not?
A: Whether the speed will carry the body past the feet: it combines position and speed.
Q: The robot is pushed. Which strategy comes after ankle and hip?
A: The step strategy: put a foot at a new place, near the capture point.
Q: Why do errors hurt more with a slow rhythm?
A: The distance between ξ and the foot grows by e^(ωT) in each step, so a longer T makes the same push much bigger.
Q: Why is a push from the side harder than one from behind?
A: Sideways the swing leg cannot easily pass the standing leg; there is little room for a rescue step.
Q: A learned policy slides its feet. Which reward is probably missing or too weak?
A: The reward for feet in the air (or the fine for sliding feet).
:::
