# Muscles: motors, gears and batteries
> Turning electricity into push. Fast and weak, or slow and strong: gears let you choose.

::: story The bicycle on the hill
Tara rides up the hill in a high gear. Her legs almost stop; it is too heavy. She changes to a low gear. Now her legs spin fast and the bicycle climbs slowly, but easily.

Nobody made her stronger. The gear **traded speed for strength**. Every robot arm does the same: a small motor spins very fast, and a gearbox turns that into a slow, strong movement.
:::

## Force and torque

- **Force** is a push or a pull. Unit: newton (N). Holding a 100 g chocolate bar takes about 1 N.
- **Torque** is a turning push. Unit: newton-metre (N·m). It is force times the distance from the hinge.

```formula
torque = force × distance
τ = F · d
```

*Read it aloud: the farther you push from the hinge, the easier it turns.* That is why the door handle is far from the hinges.

What must Bolt's shoulder hold? The arm is stretched out level: a 0.5 kg cup at 0.6 m, and the arm itself weighs 1.2 kg with its middle at 0.3 m.

```python
g = 9.81                                # gravity, metres per second squared
torque_cup = 0.5 * g * 0.6
torque_arm = 1.2 * g * 0.3
total = torque_cup + torque_arm
print(f"cup {torque_cup:.2f} N·m + arm {torque_arm:.2f} N·m = {total:.2f} N·m")
print(f"motor with a safety factor of 2: {2 * total:.1f} N·m")
```
```out
cup 2.94 N·m + arm 3.53 N·m = 6.47 N·m
motor with a safety factor of 2: 12.9 N·m
```

::: key
The arm's own weight costs more than the cup. This is the curse of robot arms: a stronger motor is heavier, and then the motor before it must be stronger too. So heavy motors sit near the base, and links are hollow.
:::

## Kinds of motors

| Motor | How it works | Used in | Remember |
|---|---|---|---|
| Brushed DC | current turns a coil; brushes switch the direction | toys | cheap; brushes wear out |
| Brushless DC (BLDC) | electronics switch the coils | drones, modern robots | strong, long life, needs a driver |
| Stepper | moves in small steps, for example 200 per turn | 3D printers | exact without a sensor, but it can lose steps |
| Hobby servo | motor, gear and position control in one small box | small arms | easy: you send an angle |
| Hydraulic | oil under pressure | diggers, older big humanoids | enormous force, heavy, can leak |
| Pneumatic | air | grippers in factories | fast open and close, hard to stop halfway |

A magnet pushes against another magnet; that is the whole secret of the electric motor. The driver switches the magnets round and round, always a little ahead, like a carrot in front of a donkey.

## Gears

A gearbox with **ratio N** does this:

```formula
torque out = torque in × N × efficiency
speed out = speed in ÷ N
```

```python
motor_torque, motor_rpm = 0.12, 6000    # a small brushless motor
for N in (1, 50, 100):
    t = motor_torque * N * (0.8 if N > 1 else 1.0)      # a gearbox loses about 20%
    print(f"ratio {N:>3}: {t:5.2f} N·m at {motor_rpm / N:6.0f} turns per minute")
```
```out
ratio   1:  0.12 N·m at   6000 turns per minute
ratio  50:  4.80 N·m at    120 turns per minute
ratio 100:  9.60 N·m at     60 turns per minute
```

| Gear type | Where | Good | Bad |
|---|---|---|---|
| Spur and planetary | mobile robots, legs | cheap, strong | **backlash**: a small free play |
| Harmonic (strain wave) | arms, wrists | almost no backlash, ratio 50 to 160 | expensive, a bit springy |
| Cycloidal | heavy arms | takes shocks | heavy |
| Belt | light arms, printers | quiet, motor can sit far away | stretches |
| Direct drive (no gear) | special arms | no friction, feels everything | huge motor needed |

::: warn Backlash and the feeling hand
Turn a loose door handle: it moves a little before anything happens. That is backlash. Two more things hide in gears: **friction**, and **reflected inertia**, which grows with N². With a ratio of 100 the tiny motor feels like something 10,000 times heavier from outside. Such a joint is stiff. If it hits you, it does not give way. Robots that work near people or run on legs therefore use low ratios (about 6 to 20) and strong flat motors. This is called **quasi-direct drive**.
:::

## How a motor is controlled

Three loops sit inside each other, like Russian dolls:

```layers
Position loop | "Go to 30 degrees." Runs about 100 to 1,000 times a second. Its answer is a wanted speed.
Speed loop | "Turn at 1 rad/s." About 1,000 times a second. Its answer is a wanted torque.
Current loop | "Give 2 amperes." 10,000 to 40,000 times a second, in the motor driver. Current makes torque.
```

For a motor, **torque is proportional to current**. So a driver that controls current controls force. That fact is behind every soft, safe robot.

What you may send to a joint:

| Command | You say | Feels like | Used for |
|---|---|---|---|
| Position | an angle | stiff | factories, easy start |
| Velocity | a speed | wheels | mobile robots |
| Torque | a force | loose, needs a good controller | legs, contact, research |
| PD targets | an angle plus "how stiff" | a spring you can choose | **most learned policies** |

The last line is important later. A policy in Isaac Lab usually does not send torque. It sends target angles 50 times a second, and a small PD controller (chapter 15) turns them into torque many hundred times a second.

## Batteries

A battery stores energy in **watt-hours** (Wh). Power in **watts** (W) is how fast you use it.

```python
battery_wh = 24 * 20                    # 24 volts, 20 ampere-hours
use = {"computer": 40, "sensors": 15, "wheels": 90, "arm": 60}
watts = sum(use.values())
print(f"{battery_wh} Wh / {watts} W = {battery_wh / watts:.1f} hours")
print(f"use only 80% to protect the battery: {0.8 * battery_wh / watts:.1f} hours")
```
```out
480 Wh / 205 W = 2.3 hours
use only 80% to protect the battery: 1.9 hours
```

Look at the computer's 40 W. A large AI brain is not free: on a small robot it can eat a quarter of the battery. That is one reason why chips for robots are measured in *work per watt*.

::: key Words that experts use
- **Actuator** is the general name for everything that moves something: electric motors, pistons, muscle wires.
- **Harmonic drive** (or strain wave gear): a flexible toothed ring inside a stiff one. Big ratio, almost no **backlash** (play), but expensive and sensitive to shocks. Many robot arms have them.
- **Quasi-direct drive:** a strong flat motor with a small gear, about 6 to 10. Weaker, but soft and **backdrivable**: a hit goes through to the motor and not into the teeth. Typical in legs.
:::

::: nv
Jetson modules let you choose a power mode. Jetson AGX Thor, for example, can be set between about 40 and 130 W. More watts, more AI, less driving time. Chapter 46.
:::

::: job
**"Why do legged robots use low gear ratios?"** A good answer has three parts: feet hit the ground, so the joint must give way (backdrivable); reflected inertia grows with the square of the ratio; and with little friction the motor current tells you the ground force, so you need no extra sensor.
:::

::: can
- I can calculate the torque a shoulder must hold.
- I can explain a gear with a bicycle, and the price you pay for a high ratio.
- I can name the three nested loops in a joint.
- I can estimate how long a battery lasts.
:::

::: quiz
Q: You hold a 2 kg bag with a straight arm, 0.6 m from the shoulder. How much torque is that?
A: 2 × 9.81 × 0.6 = 11.8 N·m.
Q: A motor gives 0.2 N·m at 3000 turns per minute. After a perfect gearbox of ratio 30?
A: 6 N·m at 100 turns per minute.
Q: Why is torque control possible by measuring only current?
A: In a motor, torque is proportional to current. With low friction in the gears, the current tells the force at the joint.
Q: What does a learned policy usually send to the joints?
A: Target positions for a PD controller, about 50 times a second. The PD controller makes the torque.
Q: What is backlash?
A: Free play in the gears: the motor turns a little before the joint moves.
:::
