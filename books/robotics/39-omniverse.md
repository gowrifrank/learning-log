# Omniverse: a workshop for digital worlds
> Not one program. A box of building blocks for people who build worlds.

::: story The model railway club
Every member of the railway club brings something else: Anu makes houses, Ravi the tracks, Mr Das the trains. In the past nothing fitted: other scales, other screws.

Then the club agreed on **one table with one rule** for connectors. Now all things fit together, trains drive through Anu's tunnels, and real lamps shine on everything.

The table is Omniverse. The rule for the connectors is OpenUSD.
:::

## What Omniverse is, and what it is not

Many beginners think Omniverse is an app like Blender. It is not. **Omniverse is a collection of libraries and services with which companies build their own 3D and simulation apps.** Isaac Sim is one such app.

| Building block | What it does |
|---|---|
| **OpenUSD** | the common format (chapter 38) |
| **RTX rendering** | light rays are followed as in nature: right shadows, reflections, glass |
| **PhysX, Newton** | movement, contact, joints (chapter 42) |
| **Kit SDK** | frame for apps: windows, menus, extensions, Python |
| **OmniGraph** | visual programming with boxes and lines |
| **Connectors** | bridges to CAD and 3D programs |
| **Replicator** | makes labelled training pictures (chapter 41) |
| **Libraries `ovrtx`, `ovphysx`, `ovstage`, `ovstorage`** | the newest direction: single parts for your own program, without the whole app *(early access, 2026)* |

## Kit: everything is an extension

**Kit** is like a box of building bricks. An app is only a list of **extensions**: one for the viewer, one for the timeline, one for the URDF importer, one from you.

```flow
extension.toml | name, version, what it needs
on_startup | runs when it is switched on
your code | window, button, logic
on_shutdown | tidy up!
```

```py
import omni.ext
import omni.ui as ui

class HelloExtension(omni.ext.IExt):
    def on_startup(self, ext_id):
        self._window = ui.Window("Hello", width=300, height=120)
        with self._window.frame:
            with ui.VStack():
                self._label = ui.Label("0 boxes")
                ui.Button("Count boxes", clicked_fn=self._count)

    def _count(self):
        import omni.usd
        stage = omni.usd.get_context().get_stage()       # the USD stage that is open now
        n = sum(1 for p in stage.Traverse() if p.GetTypeName() == "Cube")
        self._label.text = f"{n} boxes"

    def on_shutdown(self):
        self._window = None                              # otherwise the window stays as a ghost
```

If you save the file, Kit loads it again at once (**hot reload**). You see your change without a restart.

::: tip
You find out how something is done by looking at finished extensions: in the Extension Manager every extension has a folder with its source code. Reading existing code is the fastest way to learn Kit.
:::

## RTX: why light matters for robots

A camera robot sees the world through light. If the simulated light is wrong, the network learns wrong things. RTX follows single light rays: they start at the camera, bounce off surfaces and find lamps.

| Mode | How | Use |
|---|---|---|
| **Real-time** | few rays, AI removes the noise | working, robot training |
| **Interactive path tracing** | many rays, very exact | reference pictures, checking |

The same ray technique also draws **lidar and radar**: a lidar is only a lamp that measures how long its own ray took (chapter 22). That is why sensors in Isaac Sim are called *RTX sensors*.

A single ray is not hard. Here is one that hits a ball, with the same formula that runs a billion times a second in a graphics card:

```python
import numpy as np
def ray_sphere(start, direction, centre, radius):
    """distance to the ball, or None"""
    d = direction / np.linalg.norm(direction); m = start - centre
    b = m @ d; c = m @ m - radius**2; disc = b*b - c
    if disc < 0: return None                             # the ray passes by
    t = -b - np.sqrt(disc)
    return t if t > 0 else None
eye, ball, lamp = np.array([0., 0, 0]), np.array([0., 5, 0]), np.array([3., 0, 5])
for z in np.linspace(1.1, -1.1, 12):                     # a tiny picture made of letters
    row = ""
    for x in np.linspace(-1.1, 1.1, 32):
        ray = np.array([x, 4.0, z]); t = ray_sphere(eye, ray, ball, 1.0)
        if t is None: row += " "; continue
        hit = eye + t * ray / np.linalg.norm(ray); normal = hit - ball
        bright = max(0, normal @ (lamp - hit) / np.linalg.norm(lamp - hit))
        row += ".:-=+*#%@"[min(8, int(bright * 9))]      # brighter = nearer to the lamp's direction
    print(row.rstrip())
```
```out
          +*##%%@@@@@@
       -=+**##%%%@@@@@@@@
     .:-=++**###%%%%%@@@%%#
     ..:-==+++***##########
     ...::--===++++*******+
     ......:::---=========-
       ..........:::::::.
          ............
```

You have just written a renderer. It sees a ball, lit from the right above.

## Working together: live and in layers

- **Nucleus** was for years the shared store for Omniverse files. Newer setups use ordinary cloud stores with a storage library in between.
- In a **live session**, several people work on the same stage; each writes into their own layer.
- **Connectors** and importers bring in CAD data. Expect work: a CAD model has every screw thread. A simulation wants few triangles and simple collision shapes.

## From CAD to simulation: the seven steps

```flow
Import | right unit, right axis
Clean | remove screws and hidden parts
Reduce | fewer triangles, instances
Material | looks and friction
Physics | mass, collision shapes, joints
Meaning | labels such as "pallet", "shelf"
Check | validate, let it fall, look
```

This work is called **asset preparation** and is a large part of real digital twin projects. An asset in which all seven steps are right is called **SimReady** (chapter 50).

::: warn The three typical errors with assets
1. **Collision shape = exact mesh.** Slow and shaky. Take boxes, capsules or a convex decomposition.
2. **No mass given.** The program guesses from volume and density: a hollow box weighs 300 kg.
3. **Origin somewhere.** The asset turns around a point five metres away.
:::

## How to use Omniverse without the big app

For servers and pipelines there is **headless** mode (no window), streaming to the browser, and the new separate libraries: render with `ovrtx`, calculate physics with `ovphysx`, exchange scenes with `ovstage`. The direction is clear: *away from one large program, towards parts that you put into your own software*. Isaac Lab is going the same way.

::: job
**"What is the difference between Omniverse and Isaac Sim?"** Omniverse is the platform (USD, RTX, physics, Kit). Isaac Sim is a robot application built on it, with robots, sensors, ROS 2 and robot importers.

**"Why USD and not simply FBX or glTF?"** They transport finished models. USD describes a whole, layered, living scene with physics, variants and references that many tools can edit without destroying each other's work.

**"A customer has a CAD factory with 40,000 parts. How do you begin?"** Units and axes, structure (which parts move?), instances for repeated parts, payloads per hall, reduce, physics only where something is touched, labels, automatic checks. Begin with one cell, not with the factory.
:::

::: can
- I can say in two sentences what Omniverse is.
- I can explain extensions and hot reload.
- I can explain why physically right light helps a robot's camera.
- I can name the seven steps from CAD to simulation.
:::

::: quiz
Q: What connects all Omniverse tools?
A: OpenUSD, the common scene description.
Q: What is Kit?
A: The frame for building apps from extensions, with Python and C++.
Q: Why should you not use the exact mesh as a collision shape?
A: It is slow and unstable. Simple or convex shapes are faster and calmer.
Q: How is a lidar like a renderer?
A: Both follow rays until they hit something. The lidar measures the distance, the camera measures the light.
Q: What must on_shutdown do?
A: Tidy up: windows, callbacks and subscriptions, otherwise they remain after the reload.
:::
