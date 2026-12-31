# Cars that drive themselves
> The biggest robots with the strictest exam: the open street.

::: story The first driving lesson
Tara sits next to her aunt, who learns to drive. The aunt looks at the front of the car. The car goes left, right, left, right.

"Look further ahead," says the teacher. "Not at the bumper. At the end of the street."

The aunt lifts her eyes. The car goes straight like a ruler.

Tara writes in her notebook: *Where you look changes how you drive.* On this day she invented the "look-ahead distance", which stands in every textbook.
:::

## A car cannot go sideways

A car steers with its front wheels. It can never slide sideways into a parking place, though it would like to. The simplest useful picture puts both front wheels together into one, and both rear wheels too. It is called the **bicycle model**:

```formula
turning speed = v · tan(steering angle) / wheelbase
```

Now the driver. **Pure pursuit** is one of the oldest and most loved controllers: choose a point on the path some metres ahead, and steer so that a circle leads exactly there.

```python
import numpy as np
s = np.linspace(0, 80, 1601)
path = np.c_[s, 3.0 * np.sin(s / 8)]                                # a winding road
def drive(look, v=8.0, wheelbase=2.7, dt=0.02, delay=0.15):
    x, y, yaw, i, off, steer_log = 0.0, 1.0, 0.0, 0, [], []
    line = [0.0] * round(delay / dt)                                # the steering reacts late
    while x < 70:
        d = np.hypot(*(path - (x, y)).T)
        i = int(np.argmin(d)); off.append(d[i])
        j = min(i + int(np.searchsorted(d[i:], look)), len(path) - 1)
        angle = np.arctan2(path[j, 1] - y, path[j, 0] - x) - yaw    # where is the point, seen from the car?
        line.append(np.clip(np.arctan(2 * wheelbase * np.sin(angle) / d[j]), -.6, .6))
        steer = line.pop(0); steer_log.append(steer)
        x += v * np.cos(yaw) * dt; y += v * np.sin(yaw) * dt; yaw += v * np.tan(steer) / wheelbase * dt
    half = len(off) // 4                                            # leave out the start
    return 100 * np.mean(off[half:]), np.degrees(np.abs(np.diff(steer_log[half:])).mean() / dt)
for look in (2.5, 4, 6, 9, 14):
    e, w = drive(look)
    print(f"looks {look:4.1f} m ahead: {e:5.0f} cm beside the road on average, steering moves {w:5.0f}° per second")
```
```out
looks  2.5 m ahead:    24 cm beside the road on average, steering moves   135° per second
looks  4.0 m ahead:     2 cm beside the road on average, steering moves     5° per second
looks  6.0 m ahead:     5 cm beside the road on average, steering moves     4° per second
looks  9.0 m ahead:    21 cm beside the road on average, steering moves     4° per second
looks 14.0 m ahead:    69 cm beside the road on average, steering moves     3° per second
```

Too near: the wheel shakes. Too far: the car cuts the curves. Good drivers look further ahead when they are faster. Good controllers too: `look = 0.5 s · v + a few metres`.

## The classic pipeline

```flow
See | cameras, radar, laser → cars, people, lanes, lights
Where am I? | map + GPS + matching, about 10 cm
What will they do? | several possible futures for each road user
Plan | many paths, take the safest comfortable one
Control | steering, gas, brake
```

**Prediction** is the box that arms and robot dogs mostly do not have, and it is the hardest. The child looks at its ball, not at you. Will it run? A good planner does not choose one future. It drives so that *every* likely future ends well. That is called driving **defensively**.

## The new way: one network, and it must explain itself

Since about 2023 more and more teams train one large network from cameras to path (**end-to-end**). It learns from millions of kilometres. Two troubles came with it:

1. **Why** did it brake? Nobody can look inside.
2. **Rare things**, "the long tail": a sofa on the motorway, a man in a dinosaur costume, a police officer who waves you through a red light.

The newest answer is a **reasoning** model: a vision-language-action model (chapter 33) that first says in words what it sees and why it acts, and then gives the path. "The ball rolls onto the street, a child may follow, so I slow down." The words help it to transfer common sense to things that it has never seen, and people can check them.

## Testing without the street

You cannot drive enough kilometres to prove rare safety. So most kilometres happen in a computer:

| Kind | How | Weak point |
|---|---|---|
| **Open loop** (replay) | show the recording, compare the answer with the human driver | the world does not react to you |
| **Closed loop** | the simulated world changes when you act | the world must look and behave really |
| Closed track | dummy pedestrians, other test cars | few scenes, expensive |
| Street with a safety driver | the real thing | slow, rare things stay rare |

Why open loop is not enough: a network that copies "do what the car did before" looks perfect in the replay. In the real world its first small mistake leads to a place that it has never seen, and the next mistake is larger (chapter 32, *drift*).

New simulators rebuild real streets from recordings (**neural reconstruction**), so that you may drive a different path through a scene that really happened.

## Levels

| Level | Who drives | Example |
|---|---|---|
| 0–1 | you | warning, cruise control |
| 2 | the car steers, **you** watch all the time | most assistants of today |
| 3 | the car, but you must take over when asked | traffic jam on a motorway |
| 4 | the car alone, in a certain area | robotaxis in some cities |
| 5 | the car alone, everywhere | does not exist |

The dangerous step is from 2 to 3: a person who has nothing to do falls asleep. Taking over takes many seconds. So let us count what seconds mean:

```python
def stop(kmh, react, brake=7.0):
    v = kmh / 3.6
    return v * react, v * v / (2 * brake)
for kmh in (30, 50, 130):
    for who, react in (("computer 0.2 s", .2), ("person   1.2 s", 1.2)):
        a, b = stop(kmh, react)
        print(f"{kmh:3d} km/h, {who}: {a:4.1f} m before braking + {b:5.1f} m braking = {a + b:5.1f} m")
```
```out
 30 km/h, computer 0.2 s:  1.7 m before braking +   5.0 m braking =   6.6 m
 30 km/h, person   1.2 s: 10.0 m before braking +   5.0 m braking =  15.0 m
 50 km/h, computer 0.2 s:  2.8 m before braking +  13.8 m braking =  16.6 m
 50 km/h, person   1.2 s: 16.7 m before braking +  13.8 m braking =  30.4 m
130 km/h, computer 0.2 s:  7.2 m before braking +  93.1 m braking = 100.4 m
130 km/h, person   1.2 s: 43.3 m before braking +  93.1 m braking = 136.5 m
```

At 30 km/h the reaction is longer than the braking for a person. At 130 km/h the braking is the giant, because it grows with the **square** of the speed. Twice as fast means four times the braking distance. Tell this to everybody who drives you home.

## Cars teach all other robots

- **Triggers:** the car records only the interesting seconds: hard braking, a surprised driver, two sensors that disagree. This *data flywheel* is now used for every robot fleet.
- **Safety case:** a written argument with proof why the machine is safe enough. Chapter 51 has more.
- **Operational design domain (ODD):** a precise description of where the machine may work: *city X, dry or light rain, up to 50 km/h.* Write an ODD for your lawn mower too. You will be surprised.

::: key Words that experts use
- **BEV** (bird's-eye view): the pictures of all cameras are laid into one map seen from above. There, planning is easy. Most modern driving systems think in this view.
- **Occupancy:** instead of naming things, the network says for each small cube of space: free or full. This also covers things that have no name.
:::

::: nv NVIDIA and cars
- **DRIVE** is the platform for cars: computer in the car, operating system, sensors, software.
- **[Alpamayo](https://developer.nvidia.com/alpamayo)** is a family of open reasoning models for driving. In December 2026 its largest member is *Alpamayo 2 Super* with 34 billion parameters. Such a big model is a **teacher**: from it one makes a smaller one that fits into the car.
- **AlpaSim** is an open closed-loop simulator with reconstructed scenes, **AlpaGym** a framework for reinforcement learning with it, and the *Physical AI Open Datasets* contain more than 1,700 hours of driving from 25 countries.
- **Halos** (chapter 51) is the safety system from chip to test.

Versions change fast: look at the linked page.
:::

::: warn "It drove 100,000 km without an accident"
People drive hundreds of thousands of kilometres between accidents as well, and much more between bad ones. To *prove* that a car is better one needs enormous numbers of kilometres, and they must be the same kind of kilometres. Easy motorway against inner city is not a comparison.
:::

::: job
**"Your planner is perfect in replay and bad in closed loop. Why?"** In replay the car is put back to the human path after each moment. In closed loop its own small errors grow, and it comes to states that it never saw in training. Remedies: train with disturbed starts, closed-loop training or reinforcement learning in simulation, and measure closed loop from the beginning.
:::

::: can
- I can explain the bicycle model and pure pursuit.
- I can explain why looking further ahead is calmer but cuts curves.
- I can tell the difference between open-loop and closed-loop testing.
- I can calculate a stopping distance.
:::

::: quiz
Q: What happens with a very short look-ahead distance?
A: The car reacts nervously to each small error; the steering shakes.
Q: The speed doubles. How much longer is the braking distance?
A: Four times as long.
Q: Why does open-loop testing flatter a driving network?
A: Its mistakes have no consequences: the recording continues as if it had acted perfectly.
Q: What is an ODD?
A: The operational design domain: the exact conditions under which the machine is allowed to work.
Q: What is a very large open driving model used for, if it does not fit into a car?
A: As a teacher: for labels, for checking, and for training smaller models that fit.
:::
