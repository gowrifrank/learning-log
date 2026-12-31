# Senses: how a robot feels the world
> Every sensor lies a little. Good engineers know how much, and in which way.

::: story Blindfold
Tara ties a scarf around her head and walks across her room. She counts steps: *one, two, three, the bed should be here.* It is not. She was 20 centimetres off, because her steps were not all the same.

She puts out her hand and touches the wall. "Ah, there you are." At once she knows again where she is.

Counting steps is **inside** sensing. Touching the wall is **outside** sensing. Robots need both: the inside sense is fast but drifts, the outside sense is slower but tells the truth.
:::

## Two families

| Family | Question | Sensors |
|---|---|---|
| Proprioceptive (inside) | What is my body doing? | encoders, IMU, motor current |
| Exteroceptive (outside) | What is around me? | cameras, lidar, radar, touch, microphone |

Close your eyes and touch your nose. You can, because your muscles tell the brain where your arm is. That is *proprioception*. In code you will see the word shortened to **proprio**.

## The inside senses

**Encoder.** It measures the angle of a joint. A disc with stripes turns past a light, and the light counts stripes. An *incremental* encoder only counts changes and must find its zero at every start. An *absolute* encoder knows its angle at once.

```python
import math
ticks = 4096                             # steps for one full turn
error = 2 * math.pi / ticks / 2          # at most half a step wrong
arm = 0.8                                # metres from the joint to the hand
print(f"angle error up to {math.degrees(error):.3f} degrees")
print(f"at the hand that is {1000 * error * arm:.2f} mm")
```
```out
angle error up to 0.044 degrees
at the hand that is 0.61 mm
```

A tiny angle becomes a visible error at the end of a long arm. Remember this lever: **small angle, long arm, big mistake**.

**IMU** (inertial measurement unit). Your inner ear. It has:

- an **accelerometer**: feels push, and also gravity. Lying still on the table, it reads 9.81 m/s² upwards;
- a **gyroscope**: feels turning speed;
- sometimes a **magnetometer**: a compass, easily fooled by motors and steel.

::: warn The drifting gyro
To get an angle from a gyroscope you add up its turning speed. If it is wrong by only 0.01 degrees each second, after ten minutes the angle is wrong by 6 degrees. The accelerometer knows where *down* is, but shakes. Mixing the two is called **sensor fusion** (chapter 24).
:::

**Force and torque.** A six-axis sensor in the wrist measures three pushes and three twists. With it, a robot can slide a key into a lock by feeling.

## The outside senses

| Sensor | Gives | Range | Good | Weak |
|---|---|---|---|---|
| Camera (RGB) | a picture | far | cheap, rich, colours, reads signs | no direct distance; darkness |
| Stereo camera | picture and distance | 0.3 to 20 m | works outside | plain walls without texture |
| Depth camera (structured light, time of flight) | distance for each pixel | 0.2 to 10 m | easy in rooms | sunlight, glass, black or shiny things |
| Lidar | a cloud of exact points | up to 200 m | exact, works at night | price; rain, glass |
| Radar | distance and **speed** | very far | fog, rain | coarse picture |
| Ultrasonic | one distance | 4 m | very cheap | soft or slanted things |
| Tactile skin | where and how hard it is touched | contact | slipping, soft grasp | delicate, new |
| Microphone | sound | room | speech, broken bearings | noise |

::: key Rate, delay, noise
For each sensor write down three numbers: how **often** it speaks (rate, in hertz), how **old** the message is when you read it (delay), and how much it **shakes** (noise). A beautiful camera picture that is 200 milliseconds old shows where the ball *was*.
:::

## Four ways to be wrong

```layers
Noise | The value jumps around the truth. Cure: average, filter.
Bias | Always wrong by the same amount. Cure: calibrate. Averaging does not help!
Drift | The bias slowly changes, for example with temperature. Cure: check against another sensor.
Outlier | Suddenly nonsense: glass, a reflection, a lost message. Cure: throw it away, use the median.
```

Watch how average and median behave:

```python
import numpy as np
rng = np.random.default_rng(1)
truth = 2.00                             # metres to the wall
readings = truth + rng.normal(0, 0.03, 9)   # noise of 3 cm
readings[4] = 7.5                        # one outlier: a reflection
print("readings:", np.round(readings, 2))
print(f"average {readings.mean():.2f} m, median {np.median(readings):.2f} m")

biased = truth + 0.10 + rng.normal(0, 0.03, 10_000)
print(f"10,000 biased readings, average {biased.mean():.2f} m (still wrong)")
```
```out
readings: [2.01 2.02 2.01 1.96 7.5  2.01 1.98 2.02 2.01]
average 2.61 m, median 2.01 m
10,000 biased readings, average 2.10 m (still wrong)
```

One bad value pulled the average 61 centimetres away. The median did not care. And ten thousand biased readings are still biased. Write this on a card.

## A picture is only numbers

A colour image of 640 × 480 is a block of 480 × 640 × 3 = 921,600 numbers from 0 to 255. Thirty pictures a second are 27 million numbers. One lidar may give a million points a second. **That is why robots need parallel computers**, and why chapter 37 talks about GPUs.

::: nv
Isaac Sim can imitate these sensors: cameras, lidar, radar, IMU, contact and joint sensors. The rays of a simulated lidar are traced by the same hardware that draws reflections in games. A good simulated sensor also imitates the **mistakes**: noise, delay, missing pixels on glass. A robot trained with perfect eyes is helpless with real ones.
:::

::: try Feel an IMU, 10 minutes
Your phone has one. Install a sensor app, or open a web page that shows device motion. Lay the phone flat: which axis reads about 9.8? Now stand it up. Throw it gently onto a pillow: for a short moment, falling, all axes read close to zero. Falling feels like no gravity.
:::

::: job
**"The robot's position is good for one minute and then wrong. Where do you look?"** Say: this smells like drift, an inside sensor added up over time. I compare it with an outside sensor, look for bias in the gyroscope and for wrong wheel size, and check time stamps, because a constant delay looks like a drift while turning.
:::

::: can
- I can sort sensors into inside and outside.
- I can name noise, bias, drift and outlier, with a cure for each.
- I can explain why averaging does not remove bias.
- I can choose sensors for a robot in a dark, dusty warehouse and defend it.
:::

::: quiz
Q: An accelerometer lies still on a table. What does it show?
A: About 9.81 m/s² upwards. It feels the table pushing against gravity.
Q: Which sensor measures speed directly and works in fog?
A: Radar.
Q: Your depth camera shows a hole where a glass door is. Why is this dangerous and what helps?
A: The robot thinks that the way is free. Add a sensor that notices glass, such as ultrasonic, or a camera network that knows doors, and drive slower.
Q: Median or average when some readings are nonsense?
A: Median.
Q: A gyroscope has a bias of 0.02 degrees per second. How wrong is the angle after 5 minutes?
A: 0.02 × 300 = 6 degrees.
:::
