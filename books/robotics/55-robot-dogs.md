# Four legs: how robot dogs walk, climb and jump
> Twelve motors, four small feet, and the most successful legged body of all.

::: story The table that wanted to walk
Grandfather repairs a table. "Four legs," says Tara. "Can it walk?"

He lifts one leg of the table. It stands on three. He lifts the second one, the one at the opposite corner. It stands on two, for a moment, then tips.

"A slow animal keeps three feet on the floor," he says. "A fast one uses two, and is already on the next two before it tips. The question is only: **how long is a moment?**"
:::

## Why four legs won

- It can **stand still without power thinking**: three or four feet make a stable table.
- It can trot, and the fall between two diagonal feet is short.
- When one foot slips, there are three others.
- Twelve motors are affordable. A leg has hip (sideways), thigh (forward) and knee.

A biped needs two of these four advantages explained by a miracle. That is why robot dogs already do paid work: they walk through plants, tunnels and building sites, read gauges, listen to machines and look for heat.

## One leg, three angles

The foot should be *there*. Which angles? It is the two-joint arm from chapter 12, hanging down, plus one sideways joint.

```python
import numpy as np
l1, l2, l3 = 0.08, 0.21, 0.21                   # hip offset, thigh, calf in metres
def leg_ik(p, side=1):                          # p = foot seen from the hip: x forward, y left, z up
    x, y, z = p
    Z = -np.sqrt(y * y + z * z - l1 * l1)
    hip = np.arctan2(z, y) - np.arctan2(Z, side * l1)
    knee = -np.arccos((x * x + Z * Z - l2 * l2 - l3 * l3) / (2 * l2 * l3))
    thigh = np.arctan2(-x, -Z) - np.arctan2(l3 * np.sin(knee), l2 + l3 * np.cos(knee))
    return np.array([hip, thigh, knee])
def leg_fk(q, side=1):
    a, b, c = q
    X = -l2 * np.sin(b) - l3 * np.sin(b + c); Z = -l2 * np.cos(b) - l3 * np.cos(b + c); Y = side * l1
    return np.array([X, Y * np.cos(a) - Z * np.sin(a), Y * np.sin(a) + Z * np.cos(a)])
for foot in ([0, 0.08, -0.32], [0.10, 0.08, -0.28], [0.0, 0.15, -0.30]):
    q = leg_ik(foot)
    print(f"foot {foot}: hip {np.degrees(q[0]):+5.1f}°, thigh {np.degrees(q[1]):+5.1f}°, knee {np.degrees(q[2]):+6.1f}°, check {1000 * np.linalg.norm(leg_fk(q) - foot):.3f} mm")
```
```out
foot [0, 0.08, -0.32]: hip  +0.0°, thigh +40.4°, knee  -80.7°, check 0.000 mm
foot [0.1, 0.08, -0.28]: hip  +0.0°, thigh +25.3°, knee  -89.9°, check 0.000 mm
foot [0.0, 0.15, -0.3]: hip +12.8°, thigh +39.1°, knee  -78.3°, check 0.000 mm
```

*Always check IK with FK.* It is one line, and it finds nearly every sign error.

## Who carries the weight?

Four feet, one body. The floor must push up exactly as much as gravity pulls down, and the pushes must not turn the body over. That gives three equations for four unknown forces: there are many answers. The pseudo-inverse picks the gentlest one.

```python
feet = np.array([[.2, .15], [.2, -.15], [-.2, .15], [-.2, -.15]])      # front left, front right, back left, back right
def share(com, on, m=15.0):
    A = np.array([[1.0] * 4, feet[:, 0], feet[:, 1]]) * np.array(on)   # sum of forces, turning around y and x
    b = m * 9.81 * np.array([1.0, com[0], com[1]])
    f = np.linalg.pinv(A) @ b
    return f, np.abs(A @ f - b).max() < 1e-6
for text, com, on in (("standing, weight in the middle", (0, 0), (1, 1, 1, 1)), ("something heavy on the front", (.08, 0), (1, 1, 1, 1)),
                      ("trot: two diagonal feet", (0, 0), (1, 0, 0, 1)), ("trot, body 3 cm to the left", (0, .03), (1, 0, 0, 1))):
    f, ok = share(com, on)
    print(f"{text:31s}", " ".join(f"{x:5.1f}" for x in f), "N  ", "balanced" if ok else "cannot balance: it tips")
```
```out
standing, weight in the middle   36.8  36.8  36.8  36.8 N   balanced
something heavy on the front     51.5  51.5  22.1  22.1 N   balanced
trot: two diagonal feet          73.6   0.0   0.0  73.6 N   balanced
trot, body 3 cm to the left      78.9   0.0   0.0  68.3 N   cannot balance: it tips
```

In the trot, two feet make only a **line**. If the body is not exactly above the line, it begins to tip. It must be caught by the next pair of feet. So a trot is a series of short falls, like walking, only shorter.

The real controller, **MPC for legged robots**, plans these forces for the next half second, 30 to 100 times a second, with the body as one single heavy box and the legs without weight. Two conditions are always inside: feet push but never pull, and the sideways force stays inside the friction cone.

## Where to put the foot: an old trick from a hopping robot

In the 1980s Marc Raibert's machines hopped through a laboratory with an astonishingly simple rule:

```formula
foot = hip + v · T/2 + k · (v − v_wish)
```

- `v · T/2`: put the foot in the middle of the way that the hip will travel during the step. Then speed stays the same.
- `k · (v − v_wish)`: too fast? Foot a bit further forward: it brakes. Too slow? A bit further back: it pushes.

```python
def run(k, T=0.25, h=0.35, wish=1.0, steps=8):
    v, out = 0.0, []
    for _ in range(steps):
        foot = v * T / 2 + k * (v - wish)
        v += 9.81 / h * T * (v * T / 2 - foot)          # foot in front of the middle: slower
        out.append(v)
    return out
for k in (0.03, 0.10, 0.25, 0.30):
    print(f"k = {k:.2f}:", " ".join(f"{v:5.2f}" for v in run(k)))
```
```out
k = 0.03:  0.21  0.38  0.51  0.61  0.69  0.76  0.81  0.85
k = 0.10:  0.70  0.91  0.97  0.99  1.00  1.00  1.00  1.00
k = 0.25:  1.75  0.43  1.42  0.68  1.24  0.82  1.14  0.90
k = 0.30:  2.10 -0.21  2.34 -0.48  2.63 -0.79  2.98 -1.18
```

Too careful: it needs long to reach the speed. Just right: there in two or three steps. Too nervous: it swings around the wish and in the end explodes. You know this from PID (chapter 15). The same story, with feet.

## Learning on a staircase of difficulty

A policy that starts on stairs falls 100% of the time, and learns nothing from it. The solution is the **terrain curriculum**: a big playground with easy fields and hard fields. Who crosses a field moves to a harder one. Who fails moves back.

```python
rng = np.random.default_rng(1)
def train(curriculum, rounds=1500, robots=500):
    skill = np.full(robots, 2.0)                        # can climb about 2 cm at the beginning
    height = np.full(robots, 2.0 if curriculum else 20.0)
    for _ in range(rounds):
        p = 1 / (1 + np.exp(height - skill))            # the chance of success
        skill += 0.06 * 4 * p * (1 - p)                 # one learns most when it is neither easy nor impossible
        if curriculum:
            ok = rng.random(robots) < p
            height = np.clip(height + np.where(ok, 0.5, -0.5), 1, 20)
    return skill.mean()
print(f"stairs of 20 cm from the first day: climbs {train(False):.1f} cm")
print(f"with a curriculum                 : climbs {train(True):.1f} cm")
```
```out
stairs of 20 cm from the first day: climbs 2.0 cm
with a curriculum                 : climbs 25.6 cm
```

This is a toy, and I put the idea "one learns most in the middle" into it myself. But real training shows the same: without a curriculum, stairs are not learned; with it, they are.

## Teacher and student

In simulation we know everything: the exact shape of the ground, the friction, the weight in the backpack. The real dog has only its joints and a gyro, maybe a camera.

```flow
Teacher | learns with secret knowledge: ground, friction, pushes
Student | sees only what the real sensors give, plus the last half second
Copying | the student learns to act like the teacher
Real robot | guesses the ground from how its legs feel
```

The surprising result: a **blind** robot dog walks over grass, stones and stairs. It notices a step because its foot arrives too early, exactly like you in a dark cellar. With a depth camera on top it can also *plan* a jump. Researchers now train single policies that climb boxes, jump gaps and crawl under bars, see for example [one policy for all obstacles](https://arxiv.org/abs/2509.02727) or [visual parkour with a mixture of experts](https://arxiv.org/html/2604.19344); a small robot dog has [climbed steps of three times its own height](https://arxiv.org/pdf/2408.13740).

## Gaits, and why animals change them

| Gait | Feet on the floor | When |
|---|---|---|
| Crawl | always 3 | very careful, heavy load |
| Trot | 2, diagonal | the everyday gait of robot dogs |
| Pace | 2, same side | camels; swings sideways |
| Bound | front pair, back pair | jumping over something |
| Gallop | 0 to 2 | fast |

A horse changes the gait when the old one becomes expensive. When a learned policy is asked to save energy, it also starts to change gaits by itself at certain speeds. Nobody tells it. It finds the horse's reason.

::: nv
Robot dogs were the first big success of Isaac Lab and its forerunners: thousands of dogs on one graphics card learn to walk on flat ground within minutes, and on rough ground in some hours at most. The rough-terrain tasks contain the curriculum above as ready code. Train one, then switch the curriculum off and compare. It is the best afternoon experiment in this book.
:::

::: warn The four-legged classics
- **Foot slips on a smooth floor.** Trained with too much friction. Randomise it (chapter 34).
- **Motors get hot after ten minutes.** No fine for torque, or legs too bent.
- **It walks nicely and turns badly.** Turning was rare in the training wishes.
- **It stamps.** Fine the speed with which the foot hits the floor. Neighbours will thank you.
:::

::: job
**"Model-based or learned control for a robot dog?"** Say both sides. MPC: you can explain it, change the weight or the gait without training, and it has clear limits; but it needs a good state estimate and suffers when contacts surprise it. Learned: very robust on rough ground, cheap to run; but needs a good simulator, and a new wish often means new training. Then the modern answer: combine them, e.g. a learned policy inside safety limits, or MPC for the arm on top of learned legs.
:::

::: can
- I can calculate the three angles of a dog's leg and check them.
- I can explain why a trot is a series of short falls.
- I can say Raibert's foot rule in words.
- I can explain terrain curriculum and teacher–student to a friend.
:::

::: quiz
Q: Why must a slow animal keep three feet on the floor?
A: Three points make an area. If the plumb line of the centre of mass is inside, it stands even without moving.
Q: The robot runs too fast. Where does Raibert's rule put the foot?
A: A bit further forward than the neutral point, so that the leg brakes.
Q: What two conditions does every floor force have to obey?
A: The floor can only push, never pull, and the sideways part must stay inside the friction cone.
Q: How can a blind robot dog climb a stair?
A: It feels that a foot touches earlier than expected and reacts; it learned such situations in simulation.
Q: Why does the student policy exist if the teacher is better?
A: The teacher uses knowledge that only the simulator has. The real robot does not have it.
:::
