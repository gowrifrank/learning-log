# State estimation: believing two liars
> The wheel lies a little. The camera lies a little. Together they tell nearly the truth.

::: story Two watches
Tara has an old watch that is smooth but goes five minutes wrong each day. The station clock is right, but she only sees it when she passes the station.

"Which one do you trust?" asks grandfather. "Both," says Tara. "I use my watch all day. And when I pass the station, I correct it."

That is **sensor fusion**, and it flew to the Moon in 1969.
:::

## Predict, then correct

Every estimator in robotics breathes in two strokes, as Bolt did in the corridor in chapter 10:

```flow
Predict | "I drove 10 cm, so I should be here." The doubt grows
Correct | "But the camera says there." The doubt shrinks
~ again and again, 100 times a second
```

How much do we believe the new measurement? That is one number between 0 and 1, the **Kalman gain** K:

```formula
new belief = old belief + K · (measurement − old belief)
K = my doubt / (my doubt + the sensor's doubt)
```

*Am I very unsure? Then I listen to the sensor. Is the sensor bad? Then I trust myself.* Read it until it feels like common sense, because it is.

## The Kalman filter in one dimension

```python
import numpy as np
rng = np.random.default_rng(2)
true, belief, doubt = 0.0, 0.0, 0.0            # doubt = variance = σ²
wheel_noise, gps_noise = 0.05, 0.50            # σ in metres
only_wheel, err = 0.0, {"wheel": [], "gps": [], "both": []}
for step in range(400):
    go = 0.10
    true += go
    moved = go * 1.02 + rng.normal(0, wheel_noise)          # the wheel says 2% too much
    gps = true + rng.normal(0, gps_noise)

    belief += moved;            doubt += wheel_noise**2      # predict
    K = doubt / (doubt + gps_noise**2)
    belief += K * (gps - belief); doubt *= (1 - K)           # correct

    only_wheel += moved
    for name, x in (("wheel", only_wheel), ("gps", gps), ("both", belief)):
        err[name].append(abs(x - true))
for name, e in err.items():
    print(f"{name:5s}: typical error {100 * np.mean(e):5.1f} cm")
print(f"the gain settled at K = {K:.3f}")
```
```out
wheel: typical error  57.1 cm
gps  : typical error  40.6 cm
both : typical error   9.5 cm
the gain settled at K = 0.095
```

Two bad sensors, one good estimate. The filter is only four lines. It also tells you **how sure it is**, and that is often worth more than the number itself.

## More things at once

Position *and* speed *and* angle: then the numbers become tables, the same two strokes, same meaning:

```formula
predict:  x = A·x + B·u          P = A·P·Aᵀ + Q
correct:  K = P·Hᵀ·(H·P·Hᵀ + R)⁻¹   x = x + K·(z − H·x)   P = (I − K·H)·P
```

| Letter | Meaning |
|---|---|
| x, P | what I believe, and how unsure I am |
| A, B, u | how the world moves, and my commands |
| Q | how much the world surprises me |
| H | what the sensor sees of the state |
| R | how bad the sensor is |

A wonder happens: the filter can estimate things **nobody measures**. Here only the position is measured, but the speed comes out as well:

```python
dt = 0.05
A = np.array([[1, dt], [0, 1]]); H = np.array([[1.0, 0]])
Q = np.diag([1e-6, 1e-3]); R = np.array([[0.02**2]])
x, P = np.zeros(2), np.eye(2)
rng = np.random.default_rng(0)
pos, naive, last = 0.0, [], 0.0
smart, truth = [], []
for k in range(200):
    v = 0.5 if k < 100 else -0.2                            # the ball turns back
    pos += v * dt
    z = pos + rng.normal(0, 0.02)
    x = A @ x;  P = A @ P @ A.T + Q
    K = P @ H.T @ np.linalg.inv(H @ P @ H.T + R)
    x = x + K @ (z - H @ x);  P = (np.eye(2) - K @ H) @ P
    naive.append((z - last) / dt); last = z
    smart.append(x[1]); truth.append(v)
late = slice(150, 200)
print(f"speed error, simple difference: {np.std(np.array(naive)[late] - truth[-1]):.2f} m/s")
print(f"speed error, Kalman filter    : {np.std(np.array(smart)[late] - truth[-1]):.2f} m/s")
print("speed 5 and 40 steps after the turn:", round(smart[105], 2), round(smart[140], 2), "(true -0.2)")
```
```out
speed error, simple difference: 0.56 m/s
speed error, Kalman filter    : 0.03 m/s
speed 5 and 40 steps after the turn: 0.02 -0.19 (true -0.2)
```

See the price as well: after a sudden change, the filter needs time to believe it. **Smooth or quick**, you choose with Q and R. Large Q: "the world surprises me often", quick and nervous. Large R: "the sensor is bad", smooth and slow.

::: key
**Predict with the model, correct with the sensor, weigh by doubt.** If you can explain this with two watches, you know the heart of the Kalman filter.
:::

## The family

| Name | When |
|---|---|
| **Kalman filter** | everything is linear, noise is a bell curve |
| **Extended (EKF)** | bent (non-linear) world: use the slope at this place |
| **Unscented (UKF)** | bent more strongly: send a few clever test points through |
| **Particle filter** | several possible places at once ("one of three doors") |
| **Factor graph** | remember many past moments and repair them all (SLAM) |

The **complementary filter** is the little brother: trust the gyro for quick turns, and the accelerometer for the long time. One line, runs on the smallest chip, flies many toy drones:

```python
rng = np.random.default_rng(1)
angle = gyro_only = 0.0; dt = 0.01
for k in range(6000):                                       # one minute, the robot stands at 0 degrees
    gyro = 0.5 + rng.normal(0, 1.0)                         # degrees per second, always 0.5 too much
    acc = rng.normal(0, 3.0)                                # degrees, noisy but honest
    gyro_only += gyro * dt
    angle = 0.98 * (angle + gyro * dt) + 0.02 * acc
print(f"after one minute: gyro alone {gyro_only:.0f} degrees off, both together {angle:.1f} degrees off")
```
```out
after one minute: gyro alone 29 degrees off, both together 0.4 degrees off
```

::: warn The confident idiot
If you tell the filter that the sensor is better than it really is, its doubt shrinks to nearly nothing and it stops listening. It says "I am sure, ± 1 cm" and is two metres off. Test: is the real error usually inside the ± range that the filter claims? If not, your Q and R are lies.
:::

::: nv
Isaac ROS **cuVSLAM** joins stereo cameras and an IMU for exactly this purpose, on the GPU. In Isaac Sim you can give IMU, wheels and cameras realistic noise, and you know the true position, so you can *measure* how good your filter is. On a real robot that needs an expensive laboratory.
:::

::: job
**"When would you not use a Kalman filter?"** When the doubt has several peaks (kidnapped robot, identical corridors): particle filter. When the errors are not a bell curve but wild outliers: throw them out first or use a robust cost. When old measurements should be corrected later: a factor graph. And when the raw sensor is already better than you need: no filter at all; it only adds delay.
:::

::: can
- I can explain fusion with two watches.
- I can write the 1D Kalman filter from memory.
- I can explain K, Q and R in plain words.
- I can say when a particle filter is better.
:::

::: quiz
Q: The sensor is terrible. Is K near 0 or near 1?
A: Near 0. We trust our prediction.
Q: What happens to the doubt in predict and in correct?
A: It grows in predict and shrinks in correct.
Q: Why does an IMU alone drift?
A: Small constant errors (bias) are added up over time.
Q: Your filter reacts too slowly to sudden changes. Which number do you raise?
A: Q, the noise of the process. (Or lower R, if the sensor deserves it.)
Q: Which filter would you use for "I am in one of three rooms"?
A: A particle filter, because the belief has several peaks.
:::
