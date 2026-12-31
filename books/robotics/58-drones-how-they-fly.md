# Drones, part 1: standing on air
> Four propellers, no wings, no legs. How a computer turns four motor speeds into calm flight.

::: story Four people carry a tray
Tara, her brother and two cousins hold a big tray by its corners. A glass of water stands in the middle.

"Up!" All four lift the same. The glass rises. "Left!" The two on the right lift a little more, the tray tilts, and the glass slides left.

"Nobody pushed the glass," says Tara. "We only lifted *differently*!"

"You have just invented the quadcopter," says grandfather. "Now do it 500 times a second, please."
:::

## Four motors, four wishes

A quadcopter has four propellers. Two turn left, two turn right. Each one pushes air down and is itself pushed up. By mixing the four pushes you get everything:

| Wish | What the motors do |
|---|---|
| Up | all faster |
| **Roll** (tilt sideways) | left pair faster, right pair slower |
| **Pitch** (nose up or down) | back pair faster, front pair slower |
| **Yaw** (turn like a carousel) | the pair that turns one way faster, the other pair slower |

Why does the yaw trick work? A motor that turns the propeller to the left pushes the *body* to the right. With two and two the pushes cancel out. Speed up one pair, and the body turns.

This table is a matrix. It is called the **mixer**:

```python
import numpy as np
arm, spin = 0.12, 0.016                         # half distance between motors (m), turning push per newton of lift
#                front-left front-right back-left back-right
mix = np.array([[ 1,      1,     1,     1],     # total lift
                [ arm,  -arm,   arm,  -arm],    # roll:  left side up
                [-arm,  -arm,   arm,   arm],    # pitch: back side up, nose down
                [ spin, -spin, -spin,  spin]])  # yaw:   diagonal pairs
unmix = np.linalg.inv(mix)
mass = 0.8
for text, wish in (("hover", [mass * 9.81, 0, 0, 0]), ("hover + roll", [mass * 9.81, .10, 0, 0]),
                   ("hover + pitch", [mass * 9.81, 0, .10, 0]), ("hover + yaw", [mass * 9.81, 0, 0, .02])):
    print(f"{text:14s}", " ".join(f"{f:5.2f}" for f in unmix @ np.array(wish)), "N")
```
```out
hover           1.96  1.96  1.96  1.96 N
hover + roll    2.17  1.75  2.17  1.75 N
hover + pitch   1.75  1.75  2.17  2.17 N
hover + yaw     2.27  1.65  1.65  2.27 N
```

Look at the last line: a tiny turning wish of 0.02 needs *large* differences between the motors. **Yaw is the weakest direction of a quadcopter.** Good controllers give up yaw first when a motor reaches its limit.

## Why a drone must lean

The propellers push only along the body's own "up". To go forward, the drone must tilt, so that a part of the push points forward:

```formula
tilt = atan( sideways acceleration / g )
```

Want 5 m/s² forward? Tilt 27°. And the lift must grow, because a part of it no longer carries the weight. A drone that does not add lift while tilting sinks.

## Four loops, one inside the other

A drone flies with a **cascade**, chapter 15 in its purest form:

```flow
Position | 50 Hz: I am too far left → wished speed
Speed | 50 Hz: too slow → wished tilt and lift
Angle | 250 Hz: not tilted enough → wished turning speed
Turning speed | 1,000 Hz: gyro says … → motor forces
~ gyro, camera or GPS bring the news back
```

The rule: **each inner loop must be several times faster than the one around it.** Then the outer loop may pretend that the inner one is perfect.

Here is a whole drone in 2D: left-right, up-down, tilt. It flies to a point, and a gust of wind hits it after three seconds.

```python
g, J = 9.81, 0.004                              # J: how hard it is to turn the body
def fly(tilt_gain=120.0, dt=0.002, seconds=6.0):
    x = z = vx = vz = th = w = 0.0
    rows, worst_tilt = {}, 0.0
    for i in range(round(seconds / dt) + 1):
        t = i * dt
        if i % 500 == 0: rows[round(t)] = (x, z, np.degrees(th))
        ax = np.clip(2.2 * (2.0 - x) - 2.4 * vx, -5, 5)             # goal: x = 2 m
        az = np.clip(4.0 * (1.5 - z) - 3.5 * vz, -4, 6)             # goal: z = 1.5 m
        want = np.arctan2(ax, g + az)                               # lean toward the goal
        lift = np.clip(mass * (g + az) / np.cos(th), 0, 16)
        turn = J * (tilt_gain * (want - th) - 18.0 * w)             # the fast inner loop
        wind = 2.0 if 3.0 <= t < 3.4 else 0.0                       # a gust of 2 newtons
        vx += (lift * np.sin(th) / mass + wind / mass) * dt; x += vx * dt
        vz += (lift * np.cos(th) / mass - g) * dt; z += vz * dt
        w += turn / J * dt; th += w * dt
        worst_tilt = max(worst_tilt, abs(np.degrees(th)))
    return rows, worst_tilt
rows, tilt = fly()
for t, (x, z, a) in rows.items():
    print(f"t = {t} s: x = {x:5.2f} m, height = {z:5.2f} m, tilt = {a:+5.1f}°")
print(f"largest tilt {tilt:.0f}°")
rows, tilt = fly(tilt_gain=6.0)
print(f"with a lazy inner loop: x after 6 s = {rows[6][0]:.2f} m, largest tilt {tilt:.0f}°")
```
```out
t = 0 s: x =  0.00 m, height =  0.00 m, tilt =  +0.0°
t = 1 s: x =  0.92 m, height =  0.97 m, tilt =  -4.2°
t = 2 s: x =  1.83 m, height =  1.44 m, tilt =  -4.4°
t = 3 s: x =  2.00 m, height =  1.50 m, tilt =  -0.7°
t = 4 s: x =  2.34 m, height =  1.50 m, tilt =  -4.4°
t = 5 s: x =  2.09 m, height =  1.50 m, tilt =  +1.3°
t = 6 s: x =  2.01 m, height =  1.50 m, tilt =  +0.4°
largest tilt 16°
with a lazy inner loop: x after 6 s = 4.48 m, largest tilt 17°
```

The little bump after 3 seconds is the gust of wind; the drone leans against it and comes back. The last line shows the rule from above: with a slow inner loop the *same* outer loop no longer arrives. It is still far beside the goal after 6 seconds.

## What the drone knows about itself

| Sensor | Tells | Weak point |
|---|---|---|
| Gyro | turning speed, 1,000 times a second and more | drifts slowly |
| Accelerometer | which way is down (when flying calmly) | shaken by the motors |
| Magnetometer | where is north | confused by steel and by its own motors |
| Barometer | height from air pressure | a gust or an open door looks like a metre |
| GPS | place on the Earth, about 1 to 3 m | not in houses, under trees, between high walls |
| Camera looking down, distance sensor | speed over the ground, height | dark floors, water, fog |

No single one is good enough. The Kalman filter from chapter 24 mixes them. A drone is the most beautiful example of **sensor fusion**: take away the filter, and it is on the floor within a second.

## The thing that nobody sees: propeller wash

- Close to the **ground** the air cushion lifts more: the drone floats and does not want to land.
- Sinking straight down **into its own wind** makes it shake and lose lift. Pilots go down with some sideways speed.
- Close to a **ceiling** it is sucked up.
- A **thing hanging on a rope** swings. Then you control a pendulum below a pendulum.

::: key Words that experts use
- **Under-actuated:** fewer motors than ways to move. A drone has four motors and six ways to move, so it must tilt in order to go sideways. Walking robots are under-actuated too: nobody holds their body in the air.
:::

::: try The tray game
Play the story with four friends, a tray and a ball in place of the glass. Try to keep the ball in the middle with closed eyes, while a fifth person tells you where it is. Now let this person answer one second late. That is what *delay* does to a control loop.
:::

::: nv
Isaac Lab contains a quadcopter task: *hover at a goal*, with thrust and turning moments as actions. It is small and trains quickly. For more reality one adds the motor dynamics (a propeller needs about 20 to 50 ms to change its speed) and sensor delay. Researchers who landed a real drone with a policy from Isaac Lab reported that it worked on the hardware [only after they had modelled exactly these two things](https://arxiv.org/html/2506.14039v1).
:::

::: warn Spinning knives
Propellers cut fingers. Take the propellers **off** when you work on the electronics. Fly the first time in a net or in an empty field. Wear glasses. A lithium battery that is bent or swollen is a small fire that has not started yet.
:::

::: job
**"Explain the control of a quadcopter."** Draw the four loops with their rates. Say why it is underactuated: four motors, six ways to move, therefore tilt first. Mention the mixer, motor saturation and which wish you give up first (yaw). Close with estimation: the best controller is worth nothing with a bad estimate of the tilt.
:::

::: can
- I can explain roll, pitch and yaw with four people and a tray.
- I can explain what a mixer matrix does.
- I can draw the four loops and say why the inner ones are faster.
- I can name five sensors of a drone and their weak points.
:::

::: quiz
Q: How does a quadcopter turn like a carousel although all propellers push only up?
A: Each motor also pushes the body against its own turning direction. Speeding up one diagonal pair leaves a rest that turns the body.
Q: What tilt gives a forward acceleration of 9.81 m/s²?
A: atan(1) = 45°.
Q: Which of the four wishes should be given up first when a motor is at its limit?
A: Yaw. Roll and pitch keep the drone upright, lift keeps it in the air.
Q: Why does a drone need a filter for its tilt if it has a gyro and an accelerometer?
A: The gyro is quick but drifts, the accelerometer knows "down" but shakes. Together, in a filter, they give a quick and true angle.
:::
