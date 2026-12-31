# Better control: knowing instead of chasing
> PID runs after the error. A clever controller knows what is coming and pushes before the error appears.

::: story The waiter
A bad waiter looks at the soup and reacts: it spills to the left, he tilts right, it spills to the right...

A good waiter knows that the soup will move when he starts walking. He leans the plate **before** the first step. He does not wait for the mistake. He **predicts** it.
:::

## Feedforward: use what you know

In chapter 15 the arm hung below the goal, because gravity pulled and P needed an error to push at all. But we *know* gravity! So let us simply add it.

```formula
command = what I know is needed (feedforward) + small correction (feedback)
```

```python
import numpy as np
m, l, g, dt = 1.0, 0.5, 9.81, 0.002
I = m * l * l
def follow(use, seconds=4.0, kp=40, kd=4):
    th = w = 0.0; worst = 0.0
    for i in range(int(seconds / dt)):
        t = i * dt                                             # the goal swings: 0 -> 60 -> 0 degrees
        goal  = np.radians(30) * (1 - np.cos(np.pi * t))
        dgoal = np.radians(30) * np.pi * np.sin(np.pi * t)
        ddgoal= np.radians(30) * np.pi**2 * np.cos(np.pi * t)
        u = kp * (goal - th) + kd * (dgoal * (use != "PD") - w)
        if use in ("gravity", "full"): u += m * g * l * np.sin(th)
        if use == "full":              u += I * ddgoal
        w += (u - m * g * l * np.sin(th) - 0.05 * w) / I * dt; th += w * dt
        worst = max(worst, abs(np.degrees(goal - th)))
    return worst
for name in ("PD", "gravity", "full"):
    print(f"{name:8s}: largest error on the way {follow(name):5.2f} degrees")
```
```out
PD      : largest error on the way 11.80 degrees
gravity : largest error on the way  1.78 degrees
full    : largest error on the way  0.11 degrees
```

Same gains, far smaller error. Nothing was tuned. We only **told the controller what we know**. The full recipe for an arm uses the big equation of chapter 14 and is called **computed torque control** or *inverse dynamics control*:

```formula
τ = M(q)·(q̈_goal + Kd·ė + Kp·e) + C(q, q̇)·q̇ + g(q)
```

::: key
Feedforward does the big work, feedback cleans up the rest. If your feedback has to work hard, your model is missing something.
:::

## Impedance control: be a spring, not a wall

A position controller wants its position **at any price**. If a table is in the way, it pushes harder and harder until something breaks. For a robot near people, or one that puts a plug into a socket, this is wrong.

**Impedance control** says: *behave as if a spring and a damper connected the hand with the goal.*

```formula
F = K·(x_goal − x) − D·ẋ        τ = Jᵀ·F + gravity
```

With K = 300 N/m a mistake of 1 cm gives a force of 3 N, a gentle finger. With K = 5,000 N/m it gives 50 N.

```python
for K in (300, 1000, 5000):
    print(f"stiffness {K:>4} N/m, the wall is 1 cm nearer than expected: force {K * 0.01:.0f} N")
```
```out
stiffness  300 N/m, the wall is 1 cm nearer than expected: force 3 N
stiffness 1000 N/m, the wall is 1 cm nearer than expected: force 10 N
stiffness 5000 N/m, the wall is 1 cm nearer than expected: force 50 N
```

You can choose the stiffness **for each direction**: stiff to the side, soft downwards. That is how a robot wipes a table, or pushes a peg into a hole: soft in the directions where the world decides.

| Control the... | Use it when |
|---|---|
| position | nothing is touched: moving through free space |
| force | the push matters: polishing, screwing |
| impedance (the relation between both) | touch happens and you do not know exactly when |

## LQR: the fair compromise

How strong should the gains be? Fast needs much energy; saving energy is slow. **LQR** (linear quadratic regulator) lets you say what each thing *costs*, and calculates the best gains.

```formula
cost = Σ ( Q·error² + R·effort² )
```

Big Q: "I hate errors". Big R: "I hate effort". Let us balance a stick that wants to fall, like a broom on a hand:

```python
def lqr(A, B, Q, R, rounds=5000):
    P = Q.copy()
    for _ in range(rounds):                                    # go backwards through time until nothing changes
        K = np.linalg.solve(R + B.T @ P @ B, B.T @ P @ A)
        P = Q + A.T @ P @ (A - B @ K)
    return K

A = np.array([[1, dt], [g / l * dt, 1]])                       # upright stick: falls faster the more it leans
B = np.array([[0], [dt / I]])
for effort in (0.01, 1.0, 100.0):
    K = lqr(A, B, np.diag([10.0, 1.0]), np.array([[effort]]))[0]
    x = np.array([0.1, 0.0]); top = 0
    for i in range(2000):
        u = -K @ x; top = max(top, abs(u)); x = A @ x + B[:, 0] * u
        if abs(x[0]) < 0.002: break
    print(f"effort costs {effort:>6}: Kp {K[0]:5.1f}  Kd {K[1]:4.1f}  largest torque {top:.2f} N·m  calm after {i * dt:.2f} s")
```
```out
effort costs   0.01: Kp  35.5  Kd 10.5  largest torque 3.55 N·m  calm after 1.26 s
effort costs    1.0: Kp  10.7  Kd  2.5  largest torque 1.07 N·m  calm after 1.31 s
effort costs  100.0: Kp   9.8  Kd  2.2  largest torque 0.98 N·m  calm after 1.32 s
```

Even when effort is very expensive, the gains do not go to zero, because then the stick would fall. LQR works for systems that are nearly linear around one pose, such as a balancing robot or a hovering drone.

## MPC: plan, take one step, plan again

::: story Crossing the street market
Grandfather crosses the crowded market. He looks five metres ahead and plans a way. He takes **one** step. A cow moves. He plans again. One step. Plan. One step. He never finishes any plan, and he always arrives.
:::

This is **model predictive control** (MPC):

```flow
Look at the state | where am I now?
Imagine the next second | with the model, for many possible commands
Choose the cheapest | short, safe, soft, inside the limits
Do only the first step | 10 to 20 ms
~ throw the rest away and start again
```

The great strength: **limits are part of the thinking**. "The motor can give at most 80 N·m. The foot may not slip. Stay 10 cm away from the wall." PID and LQR do not know limits; MPC does. Most walking robots before the age of learning used it, and many still do.

A simple and powerful version, **MPPI**, just rolls the dice: imagine thousands of random command sequences, and take the average, where good ones count more. It fits a GPU perfectly, because all these little futures can be simulated in parallel.

```python
rng = np.random.default_rng(1)
def mppi(x, plan, n=512, noise=0.8, temperature=0.05):
    tries = plan + rng.normal(0, noise, (n, len(plan)))
    tries = np.clip(tries, -3, 3)                              # the motor is weak: at most 3 N·m
    th, w, cost = np.full(n, x[0]), np.full(n, x[1]), np.zeros(n)
    for k in range(len(plan)):                                 # 512 futures at the same time
        w = w + (tries[:, k] - m * g * l * np.sin(th) - .05 * w) / I * .04
        th = th + w * .04
        cost += (1 + np.cos(th)) + 0.01 * w**2                 # best when it points straight up
    weight = np.exp(-(cost - cost.min()) / temperature / len(plan))
    return (weight[:, None] * tries).sum(0) / weight.sum()

x, plan = np.array([0.0, 0.0]), np.zeros(40)
for step in range(150):                                        # 150 steps of 0.04 s = 6 seconds
    plan = mppi(x, plan)
    w = x[1] + (plan[0] - m * g * l * np.sin(x[0]) - .05 * x[1]) / I * .04
    x = np.array([x[0] + w * .04, w])
    plan = np.r_[plan[1:], 0.0]
    if step % 30 == 29: print(f"{(step + 1) * .04:.1f} s: {np.degrees(x[0]) % 360:5.1f} degrees")
```
```out
1.2 s: 359.6 degrees
2.4 s: 339.3 degrees
3.6 s: 333.0 degrees
4.8 s: 181.6 degrees
6.0 s: 179.9 degrees
```

The motor is too weak to lift the stick directly (it would need 4.9 N·m, it has 3). Nobody told the program the trick. It found out by itself: **swing back and forth to gain speed, then go up** to 180 degrees.

## Which one do I take?

| Situation | Start with |
|---|---|
| one motor, a simple goal | PID |
| an arm on a known path | feedforward + PD |
| touching, assembling, near people | impedance |
| balancing around one pose | LQR |
| limits matter, look ahead | MPC |
| no good model, complicated contact | learning (part 6), often with PD below |

::: job
**"Compare MPC and reinforcement learning for walking."** MPC thinks at run time, needs a model, respects limits, and you can explain why it did something. RL thinks during training, runs in microseconds, handles messy contact, but is hard to explain and depends on the simulator. Many good systems combine them: a learned policy, a safety layer with rules, PD at the bottom.
:::

::: can
- I can explain feedforward with a waiter.
- I can say why a position controller is dangerous when it touches.
- I can explain what Q and R mean.
- I can explain MPC with the crowded market.
:::

::: quiz
Q: What does feedforward need that PID does not?
A: A model, some knowledge of what the movement needs.
Q: Stiffness is 1,000 N/m. The goal is 5 mm inside a table. Force?
A: 5 N.
Q: Why does MPC only use the first step of each plan?
A: Because the world changes and the model is not perfect. Planning again corrects both.
Q: Name one thing that MPC respects naturally and LQR does not.
A: Limits, for example of torque, friction or distance.
Q: What makes MPPI good for a GPU?
A: It simulates thousands of independent futures, which can run at the same time.
:::
