# PID: the controller that runs the world
> Three small ideas: look at the error now, at its past, and where it is going.

::: story The shower
Tara turns on the shower. Cold! She turns the handle **a lot**. Still cold... then suddenly hot! She turns back. Too cold again.

Grandfather's way: *a big error, a big turn. A small error, a small turn.* When it has been a bit too cold for a while, he turns a tiny bit more. And when it gets warm **quickly**, he already stops turning before it is right.

He never heard the word, but he is a **PID controller**.
:::

## The three parts

error = wanted − measured.

| Letter | Looks at | Says | Shower |
|---|---|---|---|
| **P** proportional | the error **now** | "far away, push hard" | much too cold, a big turn |
| **I** integral | the error **added up over time** | "still not there? push a bit more" | always a bit too cold |
| **D** derivative | how **fast** the error changes | "coming fast, slow down" | quickly getting hot |

```formula
u = Kp·e + Ki·∫e dt + Kd·de/dt
```

`u` is the command (torque, power, a valve). The three K are the **gains**, and choosing them is **tuning**.

## Try it on a real problem

The pendulum of chapter 14 should go to 60 degrees and stay.

```python
import numpy as np
m, l, g, dt = 1.0, 0.5, 9.81, 0.002
def run(kp, ki, kd, goal=60, seconds=6, limit=20):
    goal, th, w, total, log = np.radians(goal), 0.0, 0.0, 0.0, []
    for _ in range(int(seconds / dt)):
        e = goal - th
        total += e * dt
        u = np.clip(kp * e + ki * total - kd * w, -limit, limit)
        w += (u - m * g * l * np.sin(th) - 0.05 * w) / (m * l * l) * dt
        th += w * dt
        log.append(np.degrees(th))
    log = np.array(log)
    inside = np.abs(log - 60) < 1
    settle = 0 if inside.all() else (len(log) - np.argmax(~inside[::-1])) * dt
    return log[-1], log.max(), settle

print("   Kp  Ki   Kd |  end    top   within 1 degree after")
for k in [(5, 0, 0.2), (20, 0, 0.2), (20, 0, 3), (100, 0, 8), (20, 20, 3), (30, 40, 4)]:
    end, top, settle = run(*k)
    print(f"{k[0]:>5} {k[1]:>3} {k[2]:>4} | {end:5.1f}  {top:5.1f}  {'never' if settle >= 5.99 else f'{settle:.2f} s'}")
```
```out
   Kp  Ki   Kd |  end    top   within 1 degree after
    5   0  0.2 |  31.0   56.0  never
   20   0  0.2 |  48.1   93.0  never
   20   0    3 |  49.3   53.3  never
  100   0    8 |  57.6   58.3  never
   20  20    3 |  60.0   61.6  1.57 s
   30  40    4 |  60.0   64.9  0.84 s
```

Read the table like a doctor:

- **Small P, no I**: it hangs too low. Gravity pulls, and a small error makes only a small push. This rest is the **steady-state error**.
- **More P, little D**: it is closer, but swings far over the goal (**overshoot**).
- **More D**: calm, but the rest error stays.
- **Very large P**: the rest gets small, but the motor works hard and noise gets loud.
- **With I**: it slowly pushes the rest away and reaches the goal exactly.

::: key
**P** pulls towards the goal. **D** is the brake. **I** kills the last small error. A PD controller is exactly a **spring** (P) with a **damper** (D), like a car's suspension.
:::

## Tuning by hand

1. All gains to zero. Raise **P** until it reacts quickly and just begins to swing.
2. Raise **D** until the swinging is gone.
3. Raise **I** slowly, only if a rest error stays.
4. Test with a push, with a weight in the hand, and in the worst pose.

For a joint with inertia I_j you can also *calculate* a good D: for "as fast as possible without overshoot" (**critically damped**):

```formula
Kd = 2·√(Kp · I_j)
```

```python
Ij = m * l * l
for kp in (20, 100, 400):
    print(f"Kp {kp:>3}: critical Kd = {2 * np.sqrt(kp * Ij):.1f}")
```
```out
Kp  20: critical Kd = 4.5
Kp 100: critical Kd = 10.0
Kp 400: critical Kd = 20.0
```

## The three traps

**Wind-up.** Hold the arm back with your hand for ten seconds. The I part adds up and up. Let go, and the arm jumps! Cure: limit the sum, or stop adding while the motor is already at its limit (*anti-windup*).

**D and noise.** The derivative of a noisy signal is wild (chapter 9). Cure: use the measured speed, filter it, and never take the derivative of the *goal*, because a new goal would give a kick.

**Delay.** A controller that reacts to old news pushes at the wrong moment. With delay, high gains swing.

```python
def with_delay(ms, kp=60, kd=6):
    n = int(ms / 1000 / dt); th = w = 0.0; old = [(0.0, 0.0)] * (n + 1); top = 0
    for i in range(int(4 / dt)):
        sth, sw = old[0]
        u = np.clip(kp * (np.radians(60) - sth) - kd * sw + m*g*l*np.sin(sth), -20, 20)
        w += (u - m*g*l*np.sin(th) - .05*w) / (m*l*l) * dt; th += w * dt
        old = old[1:] + [(th, w)]
        if i * dt > 3: top = max(top, abs(np.degrees(th) - 60))
    return top
for ms in (0, 20, 40, 80):
    print(f"delay {ms:>2} ms: after 3 seconds it still swings by {with_delay(ms):6.2f} degrees")
```
```out
delay  0 ms: after 3 seconds it still swings by   0.00 degrees
delay 20 ms: after 3 seconds it still swings by   0.00 degrees
delay 40 ms: after 3 seconds it still swings by   0.00 degrees
delay 80 ms: after 3 seconds it still swings by  95.69 degrees
```

The same gains, only older eyes, and a calm arm becomes a wild one. When your robot shakes, ask first: *how old is my measurement?*

## Where PID lives in robot learning

Most learned policies do not replace PID; they sit on top of it. The policy says "target angle 34.2°", 50 times a second. The PD controller turns this into torque, hundreds of times a second:

```formula
τ = Kp·(target − q) − Kd·q̇
```

::: nv
In Isaac Lab an **actuator model** holds these numbers: *stiffness* is Kp, *damping* is Kd, plus limits for torque and speed. If stiffness in the simulator is different from the real robot, the learned policy will fail in reality. So take the gains from the real robot, not from your taste. For legs, low gains are often better: soft joints forgive the ground.
:::

::: job
**"The robot arm oscillates around the target. What do you do?"** A structured answer: (1) look at a plot of target, position and torque; (2) is the torque at its limit? (3) lower P or raise D; (4) check delay and rate; (5) check mechanical play; (6) if only a weight changes it, think about feedforward. Say "plot" first. Good engineers look before they turn knobs.
:::

::: try Be the controller, 5 minutes
Balance a broom on your palm and look at its top. Now look only at your hand, or close one eye and move slowly. You just felt *D* and *delay* with your own body.
:::

::: can
- I can explain P, I and D with a shower.
- I can tell from a curve which part is missing.
- I can tune a controller in four steps.
- I can explain wind-up, noise in D, and delay.
:::

::: quiz
Q: The arm always stops 2 degrees below the goal. Which part helps, and what is a better way than a large I?
A: The I part removes it. Better: add the known gravity torque (feedforward), so that almost no error is left.
Q: P and D behave like which two mechanical things?
A: A spring and a damper.
Q: What is integral wind-up?
A: The sum grows while the robot cannot follow (blocked or at its limit), and later pushes far too much.
Q: You double Kp. How should Kd change to stay critically damped?
A: By the square root of 2, about 1.4 times.
Q: The policy works in simulation with stiffness 80; the real drive has 40. What will you see?
A: The real joints follow more softly and later, targets are not reached, and the policy fails or shakes.
:::
