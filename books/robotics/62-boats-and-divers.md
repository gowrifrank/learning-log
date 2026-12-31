# Robots on and under the water
> No GPS, no radio, no stopping. The sea teaches patience.

::: story The message in the well
Tara leans over the old well behind the house and shouts "Hello, Bolt!" The echo comes back late and blurred.

"If Bolt were down there," says grandfather, "Wi-Fi would not reach it. Light would not reach far. Only sound would. And sound is slow."

"Then I tell Bolt *before* it dives what it must do."

"And you wait until it comes up again. Congratulations, you are now an ocean scientist."
:::

## Three kinds

| Kind | Short name | Connection | Example of work |
|---|---|---|---|
| Boat without crew | **USV** | radio, satellite | mapping the sea floor, guarding a harbour |
| Diver on a cable | **ROV** | a long cable: power down, video up | repairing pipes, exploring wrecks |
| Free diver | **AUV** | none, or a few words by sound | long measuring trips, under ice |

And a fourth, the most patient one: the **glider**. It has no propeller. It makes itself a little heavier than water, sinks, and small wings turn the sinking into gliding forward. Then it makes itself lighter and rises. A glider needs about as much power as a bicycle lamp and travels for months.

## What is different in water

**1. Floating.** A body is pushed up by the weight of the water it pushes away (Archimedes in his bath). Heavier than that: it sinks. Lighter: it rises. Divers are built almost exactly neutral, a tiny bit light, so that a dead robot comes *up*.

**2. Drag.** Water is about 800 times denser than air. The push against you grows with the **square** of the speed:

```formula
drag = ½ · density · shape number · area · speed²
```

And power is force times speed, so power grows with the **cube**. Twice as fast costs eight times the power.

```python
import numpy as np
rho, Cd, area = 1025, 0.25, 0.05                # sea water, a slim body, front area in m²
battery, hotel = 1500, 20                       # battery in watt-hours; "hotel load": computer and sensors, in watts
def km(v, eff=0.5):
    drive = 0.5 * rho * Cd * area * v**3 / eff
    hours = battery / (drive + hotel)
    return drive, hours, hours * v * 3.6
for v in (0.5, 1.0, 1.5, 2.0, 3.0):
    d, h, r = km(v)
    print(f"{v:3.1f} m/s: motor {d:6.1f} W, {h:5.1f} hours, {r:5.0f} km")
best = max(np.arange(.3, 3, .01), key=lambda v: km(v)[2])
print(f"best speed for a long way: {best:.2f} m/s")
```
```out
0.5 m/s: motor    1.6 W,  69.4 hours,   125 km
1.0 m/s: motor   12.8 W,  45.7 hours,   165 km
1.5 m/s: motor   43.2 W,  23.7 hours,   128 km
2.0 m/s: motor  102.5 W,  12.2 hours,    88 km
3.0 m/s: motor  345.9 W,   4.1 hours,    44 km
best speed for a long way: 0.92 m/s
```

Too fast eats the battery with drag. Too slow eats it with the computer that must stay awake. There is a best speed in between, and it is slow: a walk.

**3. No radio.** Radio waves die after a few centimetres to metres in salt water. No GPS, no Wi-Fi, no remote control without a cable.

**4. Sound is the postman.** Sound travels about 1,500 m per second in water. Fast compared with air, terribly slow compared with radio, and it carries only a few words.

```python
c = 1500
for name, metres in (("across a harbour", 300), ("down to a wreck", 3800), ("to a buoy far away", 10000)):
    print(f"{name:20s} question and answer: {2 * metres / c:5.1f} s")
picture = 200_000 * 8                           # a small photo in bits
print(f"one small photo at 5,000 bits per second: {picture / 5000 / 60:.0f} minutes")
```
```out
across a harbour     question and answer:   0.4 s
down to a wreck      question and answer:   5.1 s
to a buoy far away   question and answer:  13.3 s
one small photo at 5,000 bits per second: 5 minutes
```

Nobody can steer with a joystick that answers seconds later. So the diver must decide alone. **Under water, autonomy is not a luxury.**

## Where am I? Dead reckoning with a doctor

Without GPS the robot adds up its own movement. The errors add up, too (chapter 24). The best helper is the **DVL** (Doppler velocity log): four beams of sound go down to the sea floor, and the change of their tone tells the speed over ground, just as an ambulance sounds different when it comes and goes.

What if there is no such sensor and a current pushes sideways?

```python
rng = np.random.default_rng(1)
def drift(knows_ground_speed, minutes=30, v=1.0, current=0.15):
    n = minutes * 60
    head = np.cumsum(rng.normal(0, np.radians(.02), n))         # the compass and gyro wander a little
    true = np.array([v * np.ones(n), current * np.ones(n)])     # the current pushes sideways
    felt = np.array([v * np.cos(head), v * np.sin(head)])       # without DVL: only speed through the water
    if knows_ground_speed:                                      # DVL: speed over ground, 0.5% wrong
        felt = np.array([true[0] * np.cos(head) - true[1] * np.sin(head), true[0] * np.sin(head) + true[1] * np.cos(head)]) * 1.005
    return np.hypot(*(true - felt).sum(axis=1))
print(f"without DVL: {np.mean([drift(False) for _ in range(50)]):5.0f} m lost after 1.8 km")
print(f"with DVL:    {np.mean([drift(True) for _ in range(50)]):5.0f} m lost after 1.8 km")
```
```out
without DVL:   272 m lost after 1.8 km
with DVL:       16 m lost after 1.8 km
```

The weak current of 15 cm per second alone does nearly all of the damage (0.15 m/s for 1,800 seconds is 270 m), because the robot *cannot feel it*: it swims in the moving water like a fly in a moving train.

Other helpers: come up for a GPS look, listen to sound beacons whose place is known, or compare the sea floor with a map.

## Holding a depth

Depth is the one easy thing: a pressure sensor tells it to the centimetre (one bar more every ten metres). Controlling it is a PID story with a twist. The robot is a tiny bit too light, so P and D alone leave a rest. The I part must learn how much push down is needed:

```python
def dive(ki, seconds=120, dt=.05):
    m, buoy, z, v, s = 60, 6.0, 0.0, 0.0, 0.0           # 60 kg (with the water it drags along), 6 N too light
    for _ in range(int(seconds / dt)):
        e = 10 - z                                      # goal: 10 m deep
        s = np.clip(s + e * dt, -60, 60)
        push = np.clip(12 * e - 45 * v + ki * s, -40, 40)
        v += (push - buoy - 40 * v * abs(v)) / m * dt
        z += v * dt
    return z
print(f"PD only:  {dive(0):.2f} m")
print(f"with I:   {dive(.5):.2f} m")
```
```out
PD only:  9.50 m
with I:   10.01 m
```

## Seeing in the dark

Light fades quickly in water, red first. Mud makes it worse, because a lamp lights up the mud in front of the camera, like headlights in fog. So robots look with sound: a **sonar**. It sees 100 metres through the dirtiest water, but the picture is grey, coarse and full of ghosts.

| | Camera | Sonar |
|---|---|---|
| Sees | 1 to 20 m | 10 to hundreds of metres |
| Shows | colours, letters, fish | shapes, shadows, distances |
| Fails with | mud, darkness | walls close by, smooth surfaces at an angle |

::: try The best speed
Fill a bathtub or a bucket. Pull your flat hand through the water slowly, then twice as fast. Feel the difference: not twice, but about four times the push. Now turn the hand edge first. That is the *shape number*.
:::

::: nv
A normal rigid-body simulator does not know water. People add forces per step: lift, drag, and "added mass" (the water that must move along). In Isaac Sim or Isaac Lab this is a small Warp or PyTorch function that applies a force to every body, with the formulas of this chapter. The pictures need fog and fading colours, which synthetic data can vary (chapter 41).
:::

::: warn Everything leaks
Salt water finds every hole and eats metal. Real builders use pressure tests before every dive, a leak sensor inside, a weight that drops off when the battery dies, and a note with a phone number on the outside.
:::

::: job
**"How would you design the mission of an underwater robot that inspects a pipe of 5 km?"** Start with what is impossible: no GPS, no joystick. Then: find the pipe with sonar and follow it, use the pipe itself as the landmark, DVL plus gyro in between, come up when the uncertainty is too big, record everything on board, and define what happens on each failure (leak, low battery, pipe lost, net). Finish with the energy sum.
:::

::: can
- I can explain why twice the speed costs eight times the power.
- I can explain why an underwater robot must decide alone.
- I can say what a DVL measures and why a current is invisible without it.
- I can explain the difference between ROV, AUV, USV and glider.
:::

::: quiz
Q: Why is a diving robot built a tiny bit lighter than water?
A: If everything fails, it comes up by itself and can be found.
Q: The answer from a robot 7.5 km away takes how long by sound (there and back)?
A: 15,000 m divided by 1,500 m/s = 10 seconds.
Q: Why is there a best speed for the longest range, and why is it not "as slow as possible"?
A: Drag costs more with speed, but the computer and the sensors use power all the time. Very slow means very long, so they eat the battery.
Q: What does the I part do in depth control?
A: It learns the constant push that cancels the lift, so that the last small error goes away.
:::
