# Trajectories: how to move beautifully
> Between here and there are a thousand ways to move. The best one is smooth, quick and boring.

::: story The tea on the tray
Bolt carries a cup of tea. First try: *full speed, stop!* Tea on the floor. Second try: slow, slow, slow. The tea is cold.

Grandfather carries the tea. He starts softly, is fast in the middle, and ends softly. Not one drop. "It is not about how fast you are," he says. "It is about how you **change** your speed."
:::

A **path** says *where*: a line in space. A **trajectory** says *where and when*: a place for each moment. The same path can be a disaster or a pleasure.

## Three shapes of speed

**1. Bang-bang**: full acceleration, then full brake. Fastest possible. Jerk is endless; everything shakes.

**2. Trapezoid**: speed up, stay, slow down. The speed curve looks like a trapezoid. The work horse of factories.

**3. Minimum jerk**: soft everywhere. This is how human hands move.

```svg
<svg viewBox="0 0 560 170" width="560" fill="none"><g stroke="#3b4637" stroke-width="2"><path d="M20 130H180M210 130H370M400 130H540"/></g><g stroke-width="4" stroke-linejoin="round"><path d="M20 130L100 30L180 130" stroke="#ff5d5d"/><path d="M210 130L245 50H335L370 130" stroke="#ffc53d"/><path d="M400 130C430 130 440 40 470 40S510 130 540 130" stroke="#76b900"/></g><g fill="#e9efe6" font-size="13" text-anchor="middle"><text x="100" y="154">bang-bang</text><text x="290" y="154">trapezoid</text><text x="470" y="154">minimum jerk</text></g><text x="20" y="20" fill="#9aa794" font-size="12">speed over time</text></svg>
```

## The famous smooth curve

```formula
s(u) = 10·u³ − 15·u⁴ + 6·u⁵        u goes from 0 to 1
```

At the start and the end, speed **and** acceleration are zero. You use it everywhere: `position = start + (goal − start) · s(t / T)`.

```python
import numpy as np
def smooth(u): return 10*u**3 - 15*u**4 + 6*u**5
T, dist = 1.0, 0.4
t = np.linspace(0, T, 1001)
x = dist * smooth(t / T)
v = np.gradient(x, t); a = np.gradient(v, t)
print("after 0, 25, 50, 75, 100% of the time:", np.round(x[[0, 250, 500, 750, 1000]], 3))
print(f"top speed {v.max():.2f} m/s = {v.max() / (dist / T):.3f} x the average speed")
print(f"top acceleration {a.max():.2f} m/s²")
```
```out
after 0, 25, 50, 75, 100% of the time: [0.    0.041 0.2   0.359 0.4  ]
top speed 0.75 m/s = 1.875 x the average speed
top acceleration 2.31 m/s²
```

Two numbers worth remembering: the top speed is **1.875 times** the average, and the top acceleration is **5.77 · distance / T²**. Now you can answer immediately: *"How long must this move take, if the arm can only do 2 m/s²?"*

```python
for d in (0.05, 0.2, 0.8):
    print(f"{d:.2f} m with at most 2 m/s²: {np.sqrt(5.7735 * d / 2):.2f} s")
```
```out
0.05 m with at most 2 m/s²: 0.38 s
0.20 m with at most 2 m/s²: 0.76 s
0.80 m with at most 2 m/s²: 1.52 s
```

Four times the distance needs only twice the time. That is why many small moves are slow, and one flowing move is fast.

## The trapezoid

You give a top speed and a top acceleration; it calculates the times.

```python
def trapezoid(d, vmax, amax):
    t_up = vmax / amax
    if d < vmax * t_up:                                 # too short to reach top speed: a triangle
        t_up = np.sqrt(d / amax)
        return t_up, 0.0, 2 * t_up
    t_flat = (d - vmax * t_up) / vmax
    return t_up, t_flat, 2 * t_up + t_flat

for d in (0.05, 0.5, 1.0):
    up, flat, total = trapezoid(d, vmax=1.0, amax=4.0)
    print(f"{d:.2f} m: speed up {up:.2f} s, stay {flat:.2f} s, total {total:.2f} s")
```
```out
0.05 m: speed up 0.11 s, stay 0.00 s, total 0.22 s
0.50 m: speed up 0.25 s, stay 0.25 s, total 0.75 s
1.00 m: speed up 0.25 s, stay 0.75 s, total 1.25 s
```

## All joints arrive together

Joint 1 must turn 90°, joint 2 only 10°. If each moves at its own best speed, joint 2 is finished early and the hand makes a strange curve. So: find the slowest joint, and stretch the time of the others. That is **synchronisation**.

```python
start = np.radians([0, 0, 0]); goal = np.radians([90, 10, -45])
vmax = np.array([2.0, 2.0, 3.0])                        # rad/s
T_each = 1.875 * np.abs(goal - start) / vmax
T = T_each.max()
print("each alone:", np.round(T_each, 2), "s   together:", round(T, 2), "s")
for u in (0, .5, 1): print(u, np.round(np.degrees(start + (goal - start) * smooth(u)), 1) + 0.0)
```
```out
each alone: [1.47 0.16 0.49] s   together: 1.47 s
0 [0. 0. 0.]
0.5 [ 45.    5.  -22.5]
1 [ 90.  10. -45.]
```

## Do not stop at every corner

Pick up, lift, travel, lower. With a full stop at each corner the robot looks like a robot from an old film, and loses time. **Blending**: begin the second move before the first is finished, and add them.

```python
up, over, down = np.array([0, .2]), np.array([.4, 0]), np.array([0, -.2])
t = np.linspace(0, 2.0, 2001)
for name, starts in (("stop at corners", (0, .5, 1.2)), ("blended", (0, .3, .8))):
    p = np.zeros((len(t), 2))
    for t0, T, way in zip(starts, (.5, .7, .5), (up, over, down)):      # add the three soft moves
        p += smooth(np.clip((t - t0) / T, 0, 1))[:, None] * way
    middle = p[np.argmin(np.abs(p[:, 0] - .2))]
    length = np.linalg.norm(np.diff(p, axis=0), axis=1).sum()
    print(f"{name:16s}: {starts[-1] + .5:.1f} s, height in the middle {middle[1]:.2f} m, length {length:.2f} m")
```
```out
stop at corners : 1.7 s, height in the middle 0.20 m, length 0.80 m
blended         : 1.3 s, height in the middle 0.20 m, length 0.77 m
```

A quarter of the time saved, a shorter way, the same accelerations. The curve cuts the corners like a good driver. The price: you must check that the shortcut does not hit anything.

::: key
**Smooth = soft start, soft end, no stops in between.** It saves time, energy, gears and tea.
:::

::: warn New goals in the middle of a movement
The camera says suddenly: the cup moved! If you start a fresh curve from *zero speed*, the arm jerks. The new curve must begin with the **current** speed and acceleration. A polynomial of degree 5 has six free numbers: exactly enough for place, speed and acceleration at both ends.
:::

```python
def quintic(p0, v0, a0, p1, v1, a1, T):
    A = np.array([[0,0,0,0,0,1],[0,0,0,0,1,0],[0,0,0,2,0,0],
                  [T**5,T**4,T**3,T**2,T,1],[5*T**4,4*T**3,3*T**2,2*T,1,0],[20*T**3,12*T**2,6*T,2,0,0]])
    return np.linalg.solve(A, [p0, v0, a0, p1, v1, a1])
c = quintic(0.2, 0.75, 0.0, 0.5, 0, 0, 0.6)             # at 0.2 m, moving with 0.75 m/s, new goal at 0.5 m
print("start:", round(np.polyval(c, 0), 3), "speed", round(np.polyval(np.polyder(c), 0), 3),
      "| end:", round(np.polyval(c, .6), 3), "speed", abs(round(np.polyval(np.polyder(c), .6), 3)))
```
```out
start: 0.2 speed 0.75 | end: 0.5 speed 0.0
```

::: nv
cuRobo and cuMotion create smooth trajectories with limits for speed, acceleration and jerk, together with collision checks, on the GPU. In reinforcement learning (part 6) you will meet the same wish as a *penalty for jerky actions* in the reward.
:::

::: job
**"Your robot is accurate, but it vibrates when it arrives."** Think about jerk. Use a smooth profile (minimum jerk or S-curve), look at the arm's natural frequency, avoid exciting it (input shaping), check D gain and gear play. Show that you separate *planning* reasons from *control* reasons.
:::

::: can
- I can say the difference between path and trajectory.
- I can draw the three speed shapes.
- I can calculate the time of a smooth move from its largest acceleration.
- I can explain blending and why a new goal must keep the speed.
:::

::: quiz
Q: What is zero at the start and end of a minimum-jerk move?
A: Speed and acceleration.
Q: A smooth move of 0.4 m takes 1 s. What is the top speed?
A: 1.875 × 0.4 = 0.75 m/s.
Q: Why do factories like the trapezoid?
A: It is simple, uses the speed limit well, and its time is easy to calculate.
Q: The move is too short to reach top speed. What happens to the trapezoid?
A: It becomes a triangle.
Q: You need half the time for the same distance. How much more acceleration?
A: Four times.
:::
