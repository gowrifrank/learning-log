# Change: speed, slopes and tiny steps
> Calculus for people who were told that it is hard. It is two ideas: how fast, and how much altogether.

::: story The car window
Tara looks at the kilometre stones from the car. Two stones, one minute apart. "We drive 60 kilometres an hour!" she says. She divided a **small way** by a **small time**.

Then she closes her eyes and listens to grandfather: "60 for ten minutes, 30 for ten minutes." She adds up: 10 km and 5 km. "We are 15 kilometres from home!" She added many **small ways**.

The first is a **derivative**, the second an **integral**. That is all of calculus. The rest is practice.
:::

## Derivative: how fast does it change?

```formula
speed ≈ (position now − position before) / (small time)
```

For Bolt's joints: **position** → derivative → **velocity** → derivative → **acceleration** → derivative → **jerk**. Jerk is what you feel when a driver brakes badly. Robots with much jerk shake, wear out and spill the soup.

```python
import numpy as np
dt = 0.1                                       # seconds between two measurements
t = np.arange(0, 1.01, dt)
pos = 0.5 * 2.0 * t**2                         # a constant push: acceleration of 2
vel = np.diff(pos) / dt
acc = np.diff(vel) / dt
print("velocity    ", np.round(vel, 2))
print("acceleration", np.round(acc, 2))
```
```out
velocity     [0.1 0.3 0.5 0.7 0.9 1.1 1.3 1.5 1.7 1.9]
acceleration [2. 2. 2. 2. 2. 2. 2. 2. 2.]
```

::: warn Derivatives love noise
Add a tiny error of 1 mm to each position, measured 1000 times a second. The velocity then jumps by about ±1 metre per second! A derivative makes small shaking big. That is why real robots filter velocity.
:::

## Integral: adding up small pieces

This little loop is the heart of **every physics simulator in the world**, including the ones on a graphics card:

```python
def fall(dt, height=1.0, g=9.81):
    y, v, time = height, 0.0, 0.0
    while y > 0:
        v -= g * dt                            # acceleration changes speed
        y += v * dt                            # speed changes position
        time += dt
    return time

print(f"exact answer    {np.sqrt(2 * 1.0 / 9.81):.4f} s")
for dt in (0.1, 0.01, 0.001):
    print(f"steps of {dt:<6} {fall(dt):.4f} s")
```
```out
exact answer    0.4515 s
steps of 0.1    0.5000 s
steps of 0.01   0.4500 s
steps of 0.001  0.4520 s
```

Small steps, better answer, more work. A simulator for robots usually takes steps of 1 to 10 milliseconds. This choice, **dt**, is one of the first numbers you set in Isaac Sim.

::: key
**state now + change × small time = state next.** With this line you can simulate a falling ball, a drone, a humanoid or a planet.
:::

Did you see the order? First the speed, then the position with the *new* speed. This is **semi-implicit Euler**. The other order, position first, slowly invents energy: a simulated pendulum would swing higher and higher. One swapped line, and your physics lies.

```python
def swing(new_speed_first, dt=0.01, seconds=60):
    angle, speed, highest = 0.5, 0.0, 0.0
    for i in range(int(seconds / dt)):
        a = -9.81 * np.sin(angle)              # a pendulum of 1 metre
        if new_speed_first:
            speed += a * dt; angle += speed * dt
        else:
            angle, speed = angle + speed * dt, speed + a * dt
        if i > int(0.9 * seconds / dt): highest = max(highest, abs(angle))
    return highest

print(f"started at 0.500 rad")
print(f"speed first:    after one minute it swings to {swing(True):.3f} rad")
print(f"position first: after one minute it swings to {swing(False):.3f} rad")
```
```out
started at 0.500 rad
speed first:    after one minute it swings to 0.500 rad
position first: after one minute it swings to 84.199 rad
```

## Slopes: which way is down?

Stand on a hill in fog. You cannot see the valley. But your feet feel the **slope**. Take a small step downhill, feel again, step again. You will arrive in a valley.

That is **gradient descent**. It is how inverse kinematics finds joint angles, how trajectory optimisers bend a path around a table, and **how every neural network learns**.

```python
def hill(x):  return (x - 3) ** 2 + 1          # the valley is at x = 3
def slope(x, h=1e-5): return (hill(x + h) - hill(x - h)) / (2 * h)

x = 0.0
for step in range(6):
    print(f"step {step}: x = {x:.3f}  height = {hill(x):.3f}  slope = {slope(x):.2f}")
    x -= 0.3 * slope(x)                        # 0.3 is the step size, the "learning rate"
```
```out
step 0: x = 0.000  height = 10.000  slope = -6.00
step 1: x = 1.800  height = 2.440  slope = -2.40
step 2: x = 2.520  height = 1.230  slope = -0.96
step 3: x = 2.808  height = 1.037  slope = -0.38
step 4: x = 2.923  height = 1.006  slope = -0.15
step 5: x = 2.969  height = 1.001  slope = -0.06
```

- Step too **small**: you arrive tomorrow.
- Step too **large**: you jump over the valley and climb the other side, higher each time.
- Many valleys: you may end in a small one, a **local minimum**. Start from several places.

With many inputs, there is one slope for each input. The list of all slopes is the **gradient**.

## The chain rule: how influence travels

Shoulder turns → hand moves → distance to the cup changes. How much does the distance change when the shoulder turns a little?

```formula
effect of A on C = (effect of A on B) × (effect of B on C)
```

If one degree of the shoulder moves the hand 1 cm, and 1 cm of the hand changes the distance by 0.8 cm, then one degree changes the distance by 0.8 cm. **Multiply along the chain.** A neural network with 100 layers uses the same rule 100 times, from the end to the start. This is called **backpropagation**, and now it holds no secret.

::: nv
**Warp**, NVIDIA's Python library for simulation on the GPU, can run a physics step *and* give you its gradient. Then you can ask: "How should I throw to hit the basket?" and let the slope answer. This is called **differentiable simulation**, and Newton (chapter 42) is built on Warp.
:::

::: say
Explain to somebody how a computer simulates a falling ball, using the words *speed*, *position* and *small time step*. Then explain how gradient descent walks downhill in fog.
:::

::: can
- I can explain derivative and integral with a car trip.
- I can write the two-line simulation loop in the right order.
- I can explain why velocity from noisy positions is shaky.
- I can explain gradient descent and what a too large step does.
:::

::: quiz
Q: Position in three steps of 0.1 s: 1.0, 1.2, 1.5 metres. Velocities?
A: 2 m/s, then 3 m/s.
Q: Why does a simulator not take steps of 0.5 seconds?
A: The world changes too much in one step. The result becomes wrong or explodes, and fast contacts are missed.
Q: Your loss goes up and up during training. What do you change first?
A: Make the learning rate (step size) smaller.
Q: What is jerk?
A: The change of acceleration over time. High jerk means shaking.
Q: The slope at your place is zero. Are you done?
A: Perhaps. It can be the valley, a local minimum, or even the top of a hill.
:::
