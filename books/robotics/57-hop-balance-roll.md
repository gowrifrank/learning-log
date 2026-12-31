# Hopping, balancing and rolling on legs
> Springs that run, broomsticks on two wheels, a robot on a ball, and legs that end in wheels.

::: story The pogo stick
Tara hops on her pogo stick. Boing, boing, boing. "I do nothing! It hops by itself!"

"Then stop pushing," says grandfather.

Boing, boing, boi… the hops get lower. "A bit is lost each time," says Tara, "and I push a bit into it each time."

"You found the engine of running," says grandfather. "Store, give back, and pay for the losses."
:::

## Running is hopping

When you walk, your body is a pendulum: highest in the middle of the step. When you run, it is a **ball on a spring**: *lowest* in the middle of the step. The model has the name **SLIP**, spring-loaded inverted pendulum. It fits a cockroach, a dog, a human and a kangaroo.

Why does a hop have a stable height, without anybody measuring it? A part of the energy is lost in each landing, and each push adds the same amount:

```python
def hops(h, loss=0.30, push=0.12, n=10):        # height in m; each push adds 12 cm worth of energy
    out = [h]
    for _ in range(n):
        h = (1 - loss) * h + push
        out.append(h)
    return out
for start in (0.05, 0.40, 1.00):
    print(f"start {100 * start:3.0f} cm:", " ".join(f"{100 * h:3.0f}" for h in hops(start)))
print(f"height where loss = push: {100 * 0.12 / 0.30:.0f} cm")
```
```out
start   5 cm:   5  16  23  28  32  34  36  37  38  39  39
start  40 cm:  40  40  40  40  40  40  40  40  40  40  40
start 100 cm: 100  82  69  61  54  50  47  45  43  42  42
height where loss = push: 40 cm
```

From below, from above, always to the same height. The system corrects itself. This is a **stable cycle**, and it is why early hopping robots could hop with a very simple computer.

Raibert's hopping robot was controlled by three independent little rules:

| Rule | Controls | How |
|---|---|---|
| Push the same amount each time | height | see above |
| Place the foot (chapter 55) | speed | in front brakes, behind pushes |
| Turn the hip while on the floor | upright body | a PD controller |

Three simple rules, one running robot. Whenever a problem looks too big, look for such a split.

## How stiff is a leg?

The time on the floor belongs to the spring and to the weight:

```formula
time on the floor ≈ π · √(m / k)
```

```python
import numpy as np
for name, m, k in (("robot dog, 15 kg", 15, 6_000), ("runner, 70 kg", 70, 25_000), ("the same runner, soft legs", 70, 10_000)):
    t = np.pi * np.sqrt(m / k)
    print(f"{name:27s}: {1000 * t:3.0f} ms on the floor")
```
```out
robot dog, 15 kg           : 157 ms on the floor
runner, 70 kg              : 166 ms on the floor
the same runner, soft legs : 263 ms on the floor
```

Stiff legs: short contact, large forces, fast. Soft legs: long contact, gentle, slow. A good runner changes the stiffness: soft on a hard road, stiff on a soft beach. A robot can do it in software, by changing the gains of the joints: *virtual springs*.

## Two wheels that want to fall over

A two-wheeled balancing robot is a broom on wheels. It has a wonderful property that surprises everybody: **to go forward it must first roll backward.**

Think of the broom on your palm. You want to walk to the right with it. First your hand goes *left*, so that the broom tips to the right. Then you run after it.

```python
g, l = 9.81, 0.25                               # height of the centre of mass above the axle
p = 4.0                                         # how lively the controller is (all four poles at -p)
kx = l * p**4 / g; kv = 4 * l * p**3 / g
kw = 4 * l * p + l * kv; kt = g + l * kx + 6 * l * p**2
x = v = th = w = 0.0; dt = 0.002; goal = 1.0
log = {}
for i in range(int(3 / dt) + 1):
    if i % 125 == 0: log[i * dt] = (x, np.degrees(th))
    a = kt * th + kw * w + kx * (x - goal) + kv * v             # what the wheels should do
    w += (g * np.sin(th) - a * np.cos(th)) / l * dt; th += w * dt
    v += a * dt; x += v * dt
for t in (0, .25, .5, .75, 1, 1.5, 2, 3):
    print(f"t = {t:4.2f} s: wheels at {100 * log[t][0]:+6.1f} cm, leaning {log[t][1]:+5.1f}°")
```
```out
t = 0.00 s: wheels at   +0.0 cm, leaning  +0.0°
t = 0.25 s: wheels at   -3.1 cm, leaning +11.5°
t = 0.50 s: wheels at  +11.1 cm, leaning  +8.3°
t = 0.75 s: wheels at  +36.2 cm, leaning  -0.3°
t = 1.00 s: wheels at  +59.6 cm, leaning  -4.8°
t = 1.50 s: wheels at  +87.1 cm, leaning  -4.1°
t = 2.00 s: wheels at  +96.5 cm, leaning  -1.6°
t = 3.00 s: wheels at  +99.8 cm, leaning  -0.1°
```

First a negative number, then forward, and before the goal it leans back to brake. Systems that must first go the wrong way have the name **non-minimum phase**. Aeroplanes and ships do it too. You cannot remove it by a better controller. It belongs to the body. Whoever knows this does not search for a bug that is none.

::: warn Never let the wheels hit their top speed
A balancing robot saves itself by accelerating *under* the fall. At top speed there is nothing left to accelerate with, and it falls on its nose. So the speed limit must be well below what the motor can do. That is why such vehicles push you back when you go too fast.
:::

## A robot on a ball

The **ballbot** stands on one single ball and balances in all directions. It is thin and tall like a person, moves in every direction at once, and goes gently out of the way when you push it with one finger. The maths is the broom twice: once forward, once sideways.

## Wheels at the end of legs

The best idea of the last years for mixed ground:

| | Only wheels | Only legs | Wheels on legs |
|---|---|---|---|
| Flat floor | great | expensive | great: lock the legs, roll |
| Curb, stairs | no | yes | yes: step, or roll up like a skater |
| Energy per km | small | large | small on roads |
| Control | easy | hard | hardest: both at once |

Wheel-legged dogs roll through a city at the speed of a bicycle, climb a staircase, and roll on. Two-legged ones roll like an inline skater, and jump. A learned controller finds by itself when to roll and when to step: rolling costs less energy, so it does it whenever it can.

## Robots that jump

Jumping needs power for a very short moment. Motors cannot give it, springs can. The trick of grasshoppers and fleas: **load slowly, release fast.** A small motor winds up a spring for seconds, a latch opens, and the energy comes out within milliseconds. Little spring robots jump many metres high. Larger robot dogs jump with their motors: they learn it with a curriculum, from a small hop to a wide gap.

In the air you cannot push on anything, so the path of your centre of mass is fixed. But you can **turn**: a cat turns in the air by bending its body, and a robot dog lands on its feet by swinging its legs.

::: try The broom
Balance a broom on your palm. Then ask a friend to say "right!" or "left!". Film your hand in slow motion. It goes the wrong way first. Then try a pencil: impossible. Short things fall faster: `√(l/g)` again.
:::

::: nv
A balancing pole on a cart is the first task of Isaac Lab (chapter 43). A two-wheeled robot is the same task in 3D and a very good second one: small, quick to train, and you can build the real one for little money. Compare your trained policy with the formula controller above. On this task the formula is hard to beat, and it is healthy to see that once.
:::

::: job
**"Why does your robot first move backward when it is told to go forward? Is it a bug?"** No: the body must tip forward before it can accelerate forward, and the only way to tip it is to pull the wheels back. Explain with the broom. Say what follows for planning: leave space behind the robot, send smooth speed commands, and keep a reserve of motor speed.
:::

::: can
- I can explain why running is a spring and walking a pendulum.
- I can explain why the hop height stabilises by itself.
- I can explain why a balancing robot goes backward first.
- I can say when wheels on legs are worth their price.
:::

::: quiz
Q: In which moment of the step is a runner's body lowest?
A: In the middle of the contact, when the leg spring is pressed together the most.
Q: Each hop loses 20% of its energy and the push adds 10 cm worth. Where does the height settle?
A: At 10 / 0.20 = 50 cm.
Q: Why must a balancing robot never reach its top speed?
A: To stay upright it must be able to accelerate further under its body. At top speed it cannot.
Q: What does "load slowly, release fast" mean?
A: A small motor stores energy in a spring for a long time; the spring gives it back in a very short, strong burst.
:::
