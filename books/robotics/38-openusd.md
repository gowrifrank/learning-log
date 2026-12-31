# OpenUSD: the language of 3D worlds
> A photo shows a world. A USD file *describes* it, so that many people can build it together.

::: story The theatre with transparent sheets
Tara's school makes a play. The stage builder draws the stage on a transparent sheet. The lighting girl lays **her own** sheet on top and draws lamps. The director puts a third sheet on top: "The sofa two metres to the left."

Nobody rubbed out anybody's drawing. If the director takes the sheet away, the sofa is back in its old place.

This is the big idea of USD. The sheets are called **layers**.
:::

**USD** means *Universal Scene Description*. Pixar invented it for films, because hundreds of artists had to work on one scene. Today it is **OpenUSD**, looked after by the Alliance for OpenUSD (Pixar, Adobe, Apple, Autodesk, NVIDIA and others). For robotics it is important because Isaac Sim, Isaac Lab and Omniverse store **everything** in it: geometry, material, joints, mass, sensors.

## The five basic words

| Word | Picture | Example |
|---|---|---|
| **Stage** | the whole stage, when all sheets lie on each other | what you see in the viewer |
| **Layer** | one sheet = one file | `lights.usda` |
| **Prim** | one thing on the stage, with an address | `/World/Robot/arm` |
| **Property** | something a prim has | `size = 2`, `radius = 0.1` |
| **Schema** | the form that says which properties there are | `UsdGeomCube`, `UsdPhysicsRigidBodyAPI` |

Prims form a **tree**, like folders. If you move `/World/Robot`, everything below it moves too: exactly the frames of chapter 6.

## Read your first USD file

USD files have the ending `.usda` (text, good to read), `.usdc` (binary, small and fast), `.usd` (either) or `.usdz` (a package). Here is a red cube that can fall:

```usda
#usda 1.0
(
    defaultPrim = "World"
    metersPerUnit = 1
    upAxis = "Z"
)

def Xform "World"
{
    def Cube "Box" (
        prepend apiSchemas = ["PhysicsRigidBodyAPI", "PhysicsCollisionAPI", "PhysicsMassAPI"]
    )
    {
        double size = 0.2
        float physics:mass = 0.5
        color3f[] primvars:displayColor = [(0.9, 0.1, 0.1)]
        double3 xformOp:translate = (0, 0, 1)
        uniform token[] xformOpOrder = ["xformOp:translate"]
    }
}
```

Read it aloud: "There is a World. In it is a cube called Box. It is 20 cm large, weighs half a kilogram, is red, and stands one metre high. It is a rigid body and can collide."

- `def` = "make this thing". `over` = "only change something on it". `class` = "a template".
- `apiSchemas` = stick-on labels that give a prim extra abilities. **Physics is stuck on like a label.**
- `metersPerUnit` and `upAxis`: the two most important lines for robots. Wrong: your robot is 100 times too large or lies on its back.

::: warn Centimetres!
Many programs for film and games work in **centimetres with Y up**. Robotics works in **metres with Z up**. If an imported shelf is 200 m high, look at `metersPerUnit` first.
:::

## Composition: how sheets become one stage

This is the difficult and strong part of USD. There are several ways to combine, and a clear order of who wins. The memory word is **LIVRPS** (say "liver peas"):

| | Name | What for | Everyday picture |
|---|---|---|---|
| **L** | Local (incl. sublayers) | what is written directly here | your own sheet |
| **I** | Inherits | many prims follow one template | all chairs become blue |
| **V** | Variant sets | switchable versions in one asset | the menu: gripper A, B or none |
| **R** | References | put another file in here | a photocopy of the robot plan |
| **P** | Payloads | like a reference, but loaded only when needed | the drawer that stays shut |
| **S** | Specialises | a base with the weakest opinion | a basic recipe |

From top to bottom: **the higher one wins**. (Newer versions of USD add *relocates* between I and V. The word grew to LIVERPS.)

A small calculation makes it clear. This is a mini USD in 20 lines: each source has an opinion, and the strongest opinion wins.

```python
ORDER = ["local", "inherits", "variant", "reference", "payload", "specializes"]
opinions = {                                     # who says what about /World/Robot/gripper
    "reference":   {"color": "grey", "width": 0.08, "mass": 0.7},   # from the robot's own file
    "variant":     {"width": 0.14},                                 # variant "wide" is chosen
    "local":       {"color": "green"},                              # my sheet on top
    "specializes": {"color": "white", "friction": 0.6},
}
def resolve(name):
    for source in ORDER:                         # ask the strongest first
        if name in opinions.get(source, {}): return opinions[source][name], source
    return None, "nobody"
for name in ("color", "width", "mass", "friction"):
    value, who = resolve(name)
    print(f"{name:<8} = {value!s:<6} (decided by {who})")
```
```out
color    = green  (decided by local)
width    = 0.14   (decided by variant)
mass     = 0.7    (decided by reference)
friction = 0.6    (decided by specializes)
```

::: key
Nothing is overwritten in USD. A stronger layer only lies **on top**. So if a value "does not change", somebody stronger has an opinion about it. Look in the layer stack.
:::

## References and instances: a warehouse from one shelf

A shelf file with 5 million triangles. Your warehouse has 2,000 of it. Wrong: 2,000 copies. Right: 2,000 **references** to one file, marked `instanceable = true`. Then the shelf lies in memory once. Isaac Lab does the same with its thousands of robots.

```usda
def Xform "Warehouse"
{
    def "Shelf_01" (
        instanceable = true
        prepend references = @./assets/shelf.usd@
    )
    {
        double3 xformOp:translate = (0, 0, 0)
        uniform token[] xformOpOrder = ["xformOp:translate"]
    }
    def "Shelf_02" (
        instanceable = true
        prepend references = @./assets/shelf.usd@
    )
    {
        double3 xformOp:translate = (3, 0, 0)
        uniform token[] xformOpOrder = ["xformOp:translate"]
    }
}
```

## Python and USD

```sh
pip install usd-core
```

```py
from pxr import Usd, UsdGeom, UsdPhysics, Gf

stage = Usd.Stage.CreateNew("falling_box.usda")
UsdGeom.SetStageMetersPerUnit(stage, 1.0)
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)

world = UsdGeom.Xform.Define(stage, "/World")
stage.SetDefaultPrim(world.GetPrim())

box = UsdGeom.Cube.Define(stage, "/World/Box")
box.GetSizeAttr().Set(0.2)
box.AddTranslateOp().Set(Gf.Vec3d(0, 0, 1))
UsdPhysics.RigidBodyAPI.Apply(box.GetPrim())          # stick on the label "can fall"
UsdPhysics.CollisionAPI.Apply(box.GetPrim())          # stick on the label "can collide"
UsdPhysics.MassAPI.Apply(box.GetPrim()).CreateMassAttr(0.5)

for prim in stage.Traverse():                         # walk through the tree
    print(prim.GetPath(), prim.GetTypeName())
stage.Save()
```

The same `pxr` commands work in Isaac Sim, in Omniverse, in Blender's Python and in a plain script. **This is the most portable 3D knowledge there is.**

## A robot in USD

A robot is a tree of **links** (rigid bodies) and **joints** between them.

| Part of the robot | In USD |
|---|---|
| Whole robot | `Xform` with `PhysicsArticulationRootAPI` |
| Link | `Xform` with `RigidBodyAPI`, `MassAPI` |
| Shape for collisions | simple shape or convex hull with `CollisionAPI` |
| Turning joint | `PhysicsRevoluteJoint` with `body0`, `body1`, axis, limits |
| Sliding joint | `PhysicsPrismaticJoint` |
| Motor | `PhysicsDriveAPI`: stiffness (kp), damping (kd), max. force |
| Material | `UsdPreviewSurface` or MDL; physics material for friction |

Compare it with URDF from chapter 28: the same ideas, but USD can also hold the building, the light, the camera and the variants.

### A good structure for one asset

```layers
robot.usd | the entrance: only references and variants
robot_physics.usd | mass, joints, drives, collision
robot_sensors.usd | cameras, lidar, IMU
robot_base.usd | geometry and materials
```

The designer can change the geometry, and the physics person need not notice. That is why studios and factories love it.

::: nv
**OpenUSD certifications** exist in two steps (Associate and Professional), and there is a free course on OpenUSD in NVIDIA's learning portal. In Isaac Sim, importers for URDF, MJCF, Onshape and CAD turn your robot into USD. *(as of December 2026)*
:::

::: job
**"What is the difference between a reference and a payload?"** Both bring in another file. A payload can stay unloaded, so a huge factory opens in seconds and you load only one hall.

**"Two teams change the same prim. What happens?"** Nothing is lost. Both opinions are kept in their layers. The stronger one in the LIVRPS order (or the higher sublayer) is shown.

**"Your scene with 10,000 boxes is slow."** Use instancing or a point instancer, payloads, simple collision shapes, fewer materials, and `.usdc` instead of text.
:::

::: can
- I can explain stage, layer, prim, property and schema with the theatre.
- I can read a small `.usda` file aloud.
- I know LIVRPS and who wins.
- I check `metersPerUnit` and `upAxis` first.
:::

::: quiz
Q: What is a prim?
A: One element on the stage with an address such as /World/Robot, a type and properties.
Q: How does USD add physics to a cube?
A: With applied API schemas such as PhysicsRigidBodyAPI and PhysicsCollisionAPI, like stick-on labels.
Q: The reference says "grey", your local layer says "green". What do you see?
A: Green. Local is stronger than a reference.
Q: What are variant sets good for?
A: Several versions in one asset, for example three grippers, that can be switched without copying.
Q: Why instances?
A: One geometry in memory, shown thousands of times.
:::
