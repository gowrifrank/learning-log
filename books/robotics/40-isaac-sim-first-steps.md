# Isaac Sim I: your first world
> Install, open, let a cube fall, and understand each line of it.

::: story The sandbox that keeps its promises
In Tara's sandbox a tower of sand falls over because the world is as it is. In a computer game a tower falls over because a programmer *said so*.

Isaac Sim is a computer sandbox that wants to be like the first one. Nobody writes "the cube falls". One writes "there is a cube, it weighs 1 kg, there is gravity". The falling happens by itself.
:::

## What Isaac Sim is good for

| Job | Example |
|---|---|
| Test robot software before the robot exists | the ROS 2 navigation drives through a virtual warehouse |
| Make training pictures with perfect labels | 50,000 pictures of pallets in one night (chapter 41) |
| Collect demonstrations | a person steers the virtual robot with a headset |
| Test policies | the policy from Isaac Lab in a scene with full sensors |
| Build digital twins | a factory cell with robot, belt and cameras |

## What the computer needs

*(as of December 2026, Isaac Sim 6.3; look at the [live page](https://docs.isaacsim.omniverse.nvidia.com/latest/) before you buy or install)*

| | Smallest | Good |
|---|---|---|
| Card | RTX 4080, 16 GB | RTX 5080 or better |
| Memory | 32 GB | 64 GB |
| System | Ubuntu 24.04 or 26.04, Windows 11 | same |
| ROS 2 | Jazzy or Lyrical | same |

The card needs **RT cores** (it is called "RTX"). Pure computing cards without them cannot draw the sensors. No card? **Isaac Launchable** starts it in the cloud and you see it in the browser.

## Installation with pip

```sh
python3.12 -m venv env_isaacsim
source env_isaacsim/bin/activate
pip install --upgrade pip
pip install torch==2.11.0 --index-url https://download.pytorch.org/whl/cu128
pip install "isaacsim[all,extscache]==6.3.0.0" --extra-index-url https://pypi.nvidia.com
isaacsim                      # opens the window; the first start takes several minutes
```

The quotation marks around `isaacsim[...]` protect the square brackets from the shell. The first start loads and builds many shaders. **It has not crashed.** Drink tea.

## The window in one minute

```layers
Viewport | the camera view. Alt + mouse: turn, zoom, shift. F: jump to the selected thing
Stage (right, top) | the USD tree with all prims
Property (right, bottom) | the values of the selected prim
Content (below) | files and ready assets: robots, warehouses
Console (below) | messages. Red ones are for you
Toolbar (left) | select, move, turn, and Play ▶
```

**First exercise without code:** Create → Physics → Ground Plane. Create → Shape → Cube. Lift it up. Right click → Add → Physics → *Rigid Body with Colliders*. Play. It falls. Stop: everything stands as before.

::: key
**Play** starts time. **Stop** brings everything back to the beginning. Changes *during* Play are lost at Stop. Everybody loses an hour of work once because of it. Now you need not.
:::

## Three ways to work

| Way | Who owns the loop? | Good for |
|---|---|---|
| **Window** (GUI) | the app | looking, building scenes |
| **Extension** | the app; you hang in functions | tools with buttons, hot reload |
| **Standalone script** | **you** | training, tests, data on servers |

Why does it matter? In an extension you must **not** write `while True`: the window would freeze, because your loop holds the only thread. You register a function, and the app calls it in every step. In a standalone script you call `simulation_app.update()` yourself.

## The first script, line by line

```py
from isaacsim import SimulationApp
simulation_app = SimulationApp({"headless": False})      # ALWAYS first, before all other Isaac imports

import numpy as np
import omni.timeline
import isaacsim.core.experimental.utils.stage as stage_utils
from isaacsim.core.experimental.objects import Cube
from isaacsim.core.experimental.prims import GeomPrim, RigidPrim
from isaacsim.core.simulation_manager import SimulationManager
from isaacsim.storage.native import get_assets_root_path

# 1. a floor from the asset library
stage_utils.add_reference_to_stage(
    usd_path=get_assets_root_path() + "/Isaac/Environments/Grid/default_environment.usd",
    path="/World/ground")

# 2. a cube, half a metre large, one metre high
shape = Cube(paths="/World/cube", positions=np.array([[0.0, 0.0, 1.0]]), sizes=[1.0],
             scales=np.array([[0.5, 0.5, 0.5]]), reset_xform_op_properties=True)
GeomPrim(paths=shape.paths, apply_collision_apis=True)   # it can touch things
cube = RigidPrim(paths=shape.paths)                      # it can fall

# 3. time runs
omni.timeline.get_timeline_interface().play()
simulation_app.update()
for i in range(50):
    if SimulationManager.is_simulating():
        position, orientation = cube.get_world_poses()
        speed, spin = cube.get_velocities()
        print(i, "height", position.numpy()[0][2], "speed", speed.numpy()[0][2])
    simulation_app.update()                              # one step: physics + picture

simulation_app.close()
```

*(shortened from the "Hello World" of the documentation, version 6.3)*

What happens here:

1. **`SimulationApp` first.** It starts the big machine. Only afterwards do the other modules exist. Wrong order = `ModuleNotFoundError`. This is error number one with beginners.
2. The floor is a **reference** to a USD file (chapter 38).
3. `Cube` is only a **shape**. `GeomPrim(… apply_collision_apis=True)` sticks on the label "can collide". `RigidPrim` sticks on "is a rigid body". Three separate things!
4. Everything is a **list**: `positions` has shape (1, 3), because the same command also works for 1,000 cubes.
5. The answers are arrays that may lie on the GPU. `.numpy()` brings them to the CPU (the slow bus of chapter 37).

::: warn Old recipes in the internet
Many videos use `from omni.isaac.core import World` or `DynamicCuboid`. These are the old names. Since version 6 the *Core Experimental API* above is the recommended way. If an import does not work, first compare the version of the recipe with yours.
:::

## What the cube teaches us about time

Is the printed height right? You can check it yourself, without Isaac Sim. A simulator does not solve formulas. It takes **many small steps**, and small steps make small errors.

```python
def fall(dt, height=1.0, g=9.81, t_end=.4):
    z, v, t = height, 0.0, 0.0
    while t < t_end - 1e-9:
        v -= g * dt                      # first the speed ...
        z += v * dt                      # ... then the place, with the NEW speed (semi-implicit Euler)
        t += dt
    return z
exact = 1 - .5 * 9.81 * .4**2
print(f"formula: {exact:.4f} m")
for dt in (1/30, 1/60, 1/120, 1/480):
    z = fall(dt)
    print(f"step 1/{round(1/dt):<4} s -> {z:.4f} m, error {abs(z - exact) * 1000:5.1f} mm")
```
```out
formula: 0.2152 m
step 1/30   s -> 0.1498 m, error  65.4 mm
step 1/60   s -> 0.1825 m, error  32.7 mm
step 1/120  s -> 0.1988 m, error  16.3 mm
step 1/480  s -> 0.2111 m, error   4.1 mm
```

Halve the step, and the error is halved too. Normal settings are 60 to 200 physics steps per second; for fine grasps more. **"Which physics step did you use?"** is a good question for every simulation result.

## Two clocks

| Clock | Usually | Attention |
|---|---|---|
| **Physics** (`physics dt`) | 1/60 to 1/500 s | smaller = more exact and slower |
| **Rendering** | 1/30 to 1/60 s | often every n-th physics step |
| **Your controller** | 50 to 500 Hz | must fit the physics clock |
| **Wall clock** | your watch | simulated time can run faster or slower! |

"Real-time factor 0.5" means: one second in the simulation takes two on your watch. For ROS 2 therefore set `use_sim_time`, otherwise the nodes mix up the two times.

## If something goes wrong

| What you see | Usual reason |
|---|---|
| Window stays black for minutes | shaders are being built on the first start |
| Cube falls through the floor | no collision label on one of the two, or step too large |
| Everything explodes | two things stand inside each other at the start |
| `ModuleNotFoundError` | import before `SimulationApp`, or old name |
| Robot 100 times too large | centimetres and metres |
| ROS 2 shows nothing | another `ROS_DOMAIN_ID`, or another ROS environment mixed in |

::: can
- I can install Isaac Sim or start it in the cloud.
- I can explain the three ways to work and who owns the loop.
- I can explain each line of the first script.
- I know the difference between shape, collider and rigid body.
:::

::: quiz
Q: Why must SimulationApp be created before the other imports?
A: It starts the app and loads the extensions; only then do the other modules exist.
Q: You move a shelf during Play and press Stop. Where is it?
A: Back in its old place. Changes during Play are not kept.
Q: Why does "while True" freeze an extension?
A: The app shares one main thread. Your loop never gives it back.
Q: What must a cube have so that it falls and lands on the floor?
A: Rigid body (falls), collider (touches), and a floor that has a collider too.
Q: You halve the physics step. What happens to error and computing time?
A: The error is about halved, the computing time about doubled.
:::
