# Isaac Sim II: robots, sensors and a picture factory
> A robot moves in, opens its eyes, and makes its own schoolbook.

::: story The photo album nobody had to paste
A shop wants to teach a computer to find mangoes. An uncle takes 5,000 photos. Then he draws a frame around each mango. By hand. For three weeks. On page 1,900 he falls asleep and frames a potato.

Tara says: "Why not *paint* the photos? If I paint the mango myself, I already know where it is."

This is called **synthetic data**. The painter knows each answer, because the painter made the picture.
:::

## Bring a robot in

Most robots arrive as **URDF** (from ROS) or **MJCF** (from MuJoCo). Isaac Sim has importers for both, and for Onshape, CAD and USD. After the import, check these ten points. Always. They save days.

1. Is it the right size, and does it stand upright?
2. **Fixed base** for an arm, free base for a walking or driving robot?
3. Do all joints turn in the right direction, within the right limits?
4. Mass and inertia of each link: plausible? Any with zero?
5. Collision shapes simple, and do neighbours overlap?
6. **Drives**: stiffness and damping set?
7. Torque and speed limits as in the data sheet?
8. Is self-collision on or off, and on purpose?
9. Joint **order**: the same as in your controller?
10. Let it stand still for ten seconds: does anything tremble?

## Drives: the spring and the damper

A joint drive in PhysX is the PD controller of chapter 17:

```formula
torque = stiffness · (goal − angle) + damping · (goal speed − speed)
```

- **Position drive**: stiffness high, some damping. Normal for arms.
- **Speed drive**: stiffness 0, damping high. For wheels.
- **Torque**: both 0, you give the force yourself. For your own controllers.

```py
from isaacsim.core.experimental.prims import Articulation
import numpy as np

arm = Articulation("/World/Franka")            # a wrapper around a robot that is on the stage
print(arm.dof_names)                           # ALWAYS look at the order of the joints first
arm.set_dof_position_targets(np.array([[0.0, -0.6, 0.0, -2.2, 0.0, 1.6, 0.8, 0.04, 0.04]]))
q = arm.get_dof_positions().numpy()
```

*(API of the 6.x family; compare names with the page of your version)*

::: warn The trembling robot
It nearly always is one of these: stiffness too high for the time step, a link with nearly no mass at the end of a heavy chain, overlapping collision shapes, or too few solver iterations. Change **one** thing at a time.
:::

## Sensors

| Sensor | How it is made | Typical errors |
|---|---|---|
| **Camera** (RTX) | picture with real light: colour, depth, normals, movement of pixels | camera looks along −Z in USD, along +Z in ROS |
| **Lidar, radar, ultrasound** (RTX) | rays through the scene, also knows materials | glass and mirrors behave differently, as in life |
| **IMU** | from the movement of the body | acceleration shows +9.81 at rest (chapter 5) |
| **Contact** | forces between bodies | noisy: average over some steps |
| **Joint state** | from the solver | too perfect: add noise yourself |

A simulated sensor is **too good**. Real ones are late, noisy and sometimes silent. Add these errors on purpose (chapter 34).

## Talking to ROS 2

The **ROS 2 bridge** makes the simulator look like a real robot. Your ROS nodes need not know the difference: this is the point.

```flow
Isaac Sim | publishes /clock, /tf, /camera, /scan, /joint_states
ROS 2 nodes | Nav2, MoveIt 2, your code
Isaac Sim | listens to /cmd_vel, /joint_command
```

It is usually built with **OmniGraph**, a drawing of boxes and lines: *On Playback Tick* → *Read Simulation Time* → *ROS 2 Publish Clock*. Each box does one small thing. A line from the tick decides *when*, the other lines carry *data*.

```sh
ros2 topic list                       # do the topics from the simulator arrive?
ros2 topic hz /camera/image_raw       # how often?
ros2 run nav2_bringup … --ros-args -p use_sim_time:=true
```

## Replicator: the picture factory

**Replicator** is the part for synthetic data. Four steps, always the same:

```flow
Scene | things with labels: "mango", "box"
Randomise | place, light, colour, camera, background
Render | camera + render product
Write | pictures AND answers
~ 50,000 times
```

```py
import omni.replicator.core as rep
rep.set_global_seed(42)                                         # the same factory day can be repeated
rep.orchestrator.set_capture_on_play(False)                     # I decide when a picture is taken

cube = rep.functional.create.cube(position=(0, 0, 0))
rep.functional.modify.semantics(cube, {"class": "my_cube"}, mode="add")   # the label: without it no answers!

cam = rep.functional.create.camera(position=(5, 5, 5), look_at=(0, 0, 0))
rp = rep.create.render_product(cam, (512, 512))                 # camera + size of the picture

backend = rep.backends.get("DiskBackend"); backend.initialize(output_dir="_out")
writer = rep.writers.get("BasicWriter")
writer.initialize(backend=backend, rgb=True, bounding_box_2d_tight=True, semantic_segmentation=True)
writer.attach(rp)

import random; random.seed(42)
for i in range(100):
    rep.functional.modify.position(cube, tuple(random.uniform(-1, 1) for _ in range(3)))
    rep.orchestrator.step(rt_subframes=32)                      # draw and write one picture
rep.orchestrator.wait_until_complete()                          # the last files are still being written
writer.detach(); rp.destroy()
```

*(put together from the "Getting Started Scripts" of the Replicator documentation; runs inside a standalone script after `SimulationApp`)*

- **Semantics** = the name tag on a thing. No tag, no answer in the output.
- **Annotator** = one kind of answer: `rgb`, `bounding_box_2d_tight`, `bounding_box_3d`, `semantic_segmentation`, depth, camera data.
- **Writer** = puts the answers into files (own writers for your format, for example COCO).
- **`rt_subframes`** = how often light is collected before the picture is taken. Too few after a large change gives ghost pictures of the *previous* scene.

## Why does it work with painted pictures?

Let us build the smallest picture factory in the world: 12 × 12 pixel pictures of a bright square, and a tiny finder that learns **only from painted pictures**. We test it on "real" ones, with another light and noise.

```python
import numpy as np
rng = np.random.default_rng(3)
def picture(varied):
    """a 12x12 picture; the answer (column of the square) comes free of charge"""
    c, r = rng.integers(0, 9, 2)
    light = rng.uniform(.2, 1.5) if varied else 1.0
    back = rng.uniform(0, .8) if varied else 0.0
    img = np.full((12, 12), back); img[r:r+4, c:c+4] += light
    if varied: img += rng.normal(0, .15, (12, 12)) + rng.uniform(-.4, .4) * np.linspace(0, 1, 12)
    return img.ravel(), c
def real():                                                     # the real world: dim lamp, window on the right
    c, r = rng.integers(0, 9, 2)
    img = np.full((12, 12), .35) + .3 * np.linspace(0, 1, 12); img[r:r+4, c:c+4] += .6
    return (img + rng.normal(0, .1, (12, 12))).ravel(), c
def train(varied, n=6000):
    X, y = map(np.array, zip(*[picture(varied) for _ in range(n)])); T = np.eye(9)[y]
    W1 = rng.normal(0, .1, (144, 48)); b1 = np.zeros(48); W2 = rng.normal(0, .1, (48, 9)); b2 = np.zeros(9)
    for step in range(3000):
        k = rng.integers(0, n, 64); h = np.maximum(0, X[k] @ W1 + b1); s = h @ W2 + b2
        p = np.exp(s - s.max(1, keepdims=True)); p /= p.sum(1, keepdims=True)
        g = (p - T[k]) / 64; gh = (g @ W2.T) * (h > 0)
        for w, d in ((W2, h.T @ g), (b2, g.sum(0)), (W1, X[k].T @ gh), (b1, gh.sum(0))): w -= .1 * d
    return lambda X: np.argmax(np.maximum(0, X @ W1 + b1) @ W2 + b2, 1)
Xr, yr = map(np.array, zip(*[real() for _ in range(1000)]))
for name, varied in (("always the same light", False), ("randomised light, wall, noise", True)):
    print(f"trained on painted pictures, {name:<30}: {np.mean(train(varied)(Xr) == yr):6.1%} right on 'real' pictures")
```
```out
trained on painted pictures, always the same light         :  56.0% right on 'real' pictures
trained on painted pictures, randomised light, wall, noise :  99.1% right on 'real' pictures
```

Same number of pictures, same network. Only the **variety** was different. This is the whole secret of domain randomisation for cameras.

## A good recipe for synthetic data

1. **Begin with the test**: 200 to 500 *real* labelled pictures that you never train with.
2. First data set small: 1,000 pictures. Look at 50 of them **with your own eyes**, with frames drawn in.
3. Train, test on the real ones, collect the errors.
4. Change the factory so that it makes more of what went wrong (backlight? half hidden?).
5. Mix in a few real pictures. A few hundred real ones often help more than another 50,000 painted ones.
6. Try a world model for variety in look (Cosmos, chapter 48).

::: nv
Other data tools in Isaac Sim: **MobilityGen** records drives of mobile robots, **grasping data tools** test thousands of grips, and the recorder saves what a person shows. The Replicator data can then go straight to training on the same card.
:::

::: job
**"Your detector is 98% right on synthetic data and 61% on real data. What now?"** Look at the errors, sort them (light? size? hidden? background?). Compare the statistics of both picture sets. Check camera model and compression. Then vary exactly what is missing, add distractor objects, mix a few real pictures, and measure again on the same fixed real test.

**"Which labels can you get that no human could draw?"** Exact depth, 6D poses, surface normals, movement of every pixel, and the hidden part of objects.
:::

::: can
- I check ten points after each robot import.
- I can set position, speed and torque drives.
- I can explain the four steps of Replicator.
- I can explain why variety matters more than the number of pictures.
:::

::: quiz
Q: Which drive settings does a wheel need?
A: Stiffness 0 and high damping: a speed drive.
Q: Your bounding box files are empty. What did you probably forget?
A: The semantic labels on the objects.
Q: Why does a simulated camera in ROS often look in the wrong direction?
A: USD cameras look along −Z with Y up, ROS optical frames along +Z with Y down. A rotation is missing.
Q: What are rt_subframes for?
A: The renderer collects light over several sub-pictures, so that no ghosts of the old scene remain.
Q: Why keep real pictures if you can paint a million?
A: As an honest test, and because a few in training close the last gap.
:::
