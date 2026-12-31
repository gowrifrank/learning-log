# SLAM: drawing the map while being lost
> To make a map you must know where you are. To know where you are, you need a map. Robots do both at once.

::: story The new city
Grandfather and Tara arrive in a foreign city. They walk and draw a map: bakery, bridge, red house. After an hour the lines look strange. The streets do not fit.

Then: "The bakery! We were here before!" Tara looks at her map: by her drawing they should be 200 steps away from the bakery. So she bends the whole map a little until both bakeries fall on the same spot. And suddenly **all** the streets fit.

This moment is called **loop closure**, and it is the magic of SLAM.
:::

**SLAM** = simultaneous localisation and mapping.

## The parts

```flow
Front end: follow | which points of this picture did I see in the last one? how did I move?
Local map | make the last few pictures fit well
Loop closure | have I been here before?
Back end: repair | bend the whole past so that everything fits
~ go on driving
```

## Little points that you recognise

A **feature** is a place in the picture that you will find again: a corner, not a white wall. The computer describes the surroundings with a short list of numbers. Two pictures → the same features → from their movement you calculate how the camera moved. This is **visual odometry**.

Not all pairs are right; some corners look alike. So we use **RANSAC**, a democratic trick: take a few random pairs, calculate the movement, count how many others agree. Repeat. The movement with the most votes wins, and the liars are thrown out.

```python
import numpy as np
rng = np.random.default_rng(0)
true_move = np.array([12.0, -5.0])
a = rng.uniform(0, 400, (60, 2)); b = a + true_move + rng.normal(0, .5, (60, 2))
b[:24] = rng.uniform(0, 400, (24, 2))                        # 40% of the pairs are wrong!
best = (0, None)
for _ in range(50):
    i = rng.integers(60)
    guess = b[i] - a[i]
    votes = np.linalg.norm(b - a - guess, axis=1) < 2
    if votes.sum() > best[0]: best = (votes.sum(), votes)
print("average of all pairs :", np.round((b - a).mean(0), 1), " <- fooled by the liars")
print("RANSAC               :", np.round((b - a)[best[1]].mean(0), 1), f" with {best[0]} votes")
```
```out
average of all pairs : [ 2.4 18.9]  <- fooled by the liars
RANSAC               : [11.9 -5. ]  with 36 votes
```

Remember RANSAC. It also finds the table in a point cloud, lines in a picture and the pose of an object. It appears in many interviews.

## Repairing the past: the pose graph

Each moment is a **knot**. Between neighbours there is a rubber band: "from here to there I drove 1 metre forward". When we come back to a known place, there is a new band from the end to the start: "these two are the same place!". Then let all bands pull. The knots move until everybody is as happy as possible.

```python
# a robot drives a square, 10 steps of 1 m per side. Its gyro always turns a bit too much, and its wheels slip a little.
rng = np.random.default_rng(3)
steps = 40
turn = np.where(np.arange(steps) % 10 == 9, np.pi / 2, 0.0)
def walk(heading, length):                                   # headings and step lengths -> places
    go = length[:, None] * np.stack([np.cos(heading[:-1]), np.sin(heading[:-1])], 1)
    return np.vstack([[0, 0], np.cumsum(go, 0)]), go
true, _ = walk(np.r_[0, np.cumsum(turn)], np.ones(steps))
felt = turn + np.radians(1.2) + rng.normal(0, .01, steps)    # what the gyro says
length = 1 + rng.normal(0, .03, steps)                       # what the wheels say
heading = np.r_[0, np.cumsum(felt)]
guess, _ = walk(heading, length)

def relax(d, closing):                                       # rubber bands between neighbours + one band end -> start
    n = steps + 1; A = np.zeros((steps + 2, n)); y = np.zeros((steps + 2,) + d.shape[1:])
    A[0, 0] = 100                                            # knot 0 is nailed to the floor
    for k in range(steps): A[k+1, k], A[k+1, k+1], y[k+1] = -1, 1, d[k]
    A[-1, 0], A[-1, -1], y[-1] = -20, 20, 20 * np.asarray(closing)
    return np.linalg.lstsq(A, y, rcond=None)[0]

heading2 = relax(felt, 2 * np.pi)                            # "The bakery! And I look the same way as at the start."
_, go = walk(heading2, length)
fixed = relax(go, [0, 0])                                    # "... and I stand at the same place."
for name, p in (("before", guess), ("after ", fixed)):
    print(name, f"the end is {np.linalg.norm(p[-1] - p[0]):.2f} m from the start, largest error on the way {np.linalg.norm(p - true, axis=1).max():.2f} m")
```
```out
before the end is 5.67 m from the start, largest error on the way 5.67 m
after  the end is 0.00 m from the start, largest error on the way 0.17 m
```

One single "I was here before" repaired the **whole** way, not only its end. Notice the order: first the angles, then the places, because a small wrong angle makes a large wrong place. Real back ends relax angles and places together, a few times in a row, with thousands of knots.

::: key
Odometry drifts always. **Only recognising an old place** removes the drift. That is why robots like to drive in circles.
:::

## What kind of map?

| Map | Looks like | For |
|---|---|---|
| Occupancy grid | squares: free, full, unknown | driving robots |
| Point cloud | millions of dots | measuring, lidar |
| Distance field (TSDF, ESDF) | "how far to the next wall?" | planners: quick collision check |
| Mesh | surfaces | pictures for humans, simulation |
| Neural (NeRF, Gaussian splats) | looks like a photo from each side | digital twins, training pictures |
| Semantic map | "the kitchen; a chair" | robots that get orders in words |

An **occupancy grid** keeps for each cell a belief, and the rule of chapter 10 updates it. In *log-odds* form it becomes just adding:

```python
odds = 0.0                                                  # 0 = "I do not know"
for hit in (1, 1, 0, 1, 1):                                  # the laser saw: full, full, free, full, full
    odds += 0.85 if hit else -0.4
    print(f"{'full' if hit else 'free'} -> {100 / (1 + np.exp(-odds)):.0f}% sure that it is a wall")
```
```out
full -> 70% sure that it is a wall
full -> 85% sure that it is a wall
free -> 79% sure that it is a wall
full -> 90% sure that it is a wall
full -> 95% sure that it is a wall
```

## Lidar or camera?

| | Camera | Lidar |
|---|---|---|
| Price, weight | low | higher |
| Dark room | bad | good |
| Long white corridor | bad, nothing to see | also bad, looks the same everywhere |
| Glass | bad | bad |
| Recognising places | very good | medium |

Good robots use cameras, an IMU, and wheels together. When all are lost, the honest answer is: stop, and say *"I am lost"*.

::: key Words that experts use
- **Bundle adjustment:** moves all cameras *and* all points a little until the pictures fit together best. It is the pose graph with the points included.
- **Factor graph:** the general name for such nets of guesses and measurements. **GTSAM** and **Ceres** are two well-known programs that solve them.
:::

::: nv
**cuVSLAM** (Isaac ROS) does visual SLAM on the GPU with one or several stereo cameras. **nvblox** builds a 3D distance field from depth pictures in real time, which feeds Nav2 or cuRobo. **NuRec** and Gaussian splatting tools turn photos of a real hall into a scene that you can open in Isaac Sim.
:::

::: warn Moving things
SLAM believes that the world stands still. A hall full of people and forklifts breaks this. Cures: mask out people and vehicles, trust the IMU, and never put a parked car into the permanent map.
:::

::: job
**"The robot's map has two parallel walls where there is only one. Why?"** Drift: it saw the wall twice, from places it believed to be different. Missing or wrong loop closure. Check: wheel slip, time stamps between sensors, extrinsics between lidar and base, and whether loops are detected. A *wrong* loop closure is worse than none, because it tears the map apart, so ask for strong evidence.
:::

::: can
- I can explain why SLAM is a hen-and-egg problem.
- I can explain RANSAC as voting.
- I can explain loop closure with the bakery.
- I can choose a map type for a task.
:::

::: quiz
Q: What is the difference between odometry and SLAM?
A: Odometry only adds up movements and drifts. SLAM also builds a map, recognises old places and repairs the past.
Q: Why are white walls bad for visual SLAM?
A: They have no features to recognise.
Q: Why does RANSAC survive 40% wrong pairs?
A: Wrong pairs do not agree with each other. Only the right movement collects many votes.
Q: Which map helps a planner to ask "how far is the nearest obstacle"?
A: A distance field (ESDF).
Q: What is more dangerous, a missed or a wrong loop closure?
A: A wrong one. It joins places that are different and destroys the map.
:::
