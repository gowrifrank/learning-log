# Isaac ROS: fast eyes for a ROS 2 robot
> You know ROS 2. Now give it senses that run on the graphics chip.

::: story The post office with a pneumatic tube
In chapter 27 ROS 2 was a post office. Letters are carried from desk to desk.

One day somebody sends elephants. Thirty elephants each second. (An elephant is a camera picture.) The postmen copy each elephant at every desk, because that is how the post works. In the evening the postmen are half dead, and nobody has read a single letter.

"Leave the elephant in the yard," says grandfather, "and send a note: *it stands in place 7*."
:::

## What Isaac ROS is

**A collection of ready ROS 2 packages that do their heavy work on the GPU.** You start them like every ROS 2 program and speak with them through topics. They run on a Jetson in the robot and on a PC with an NVIDIA card.

| Package | Answers the question | Chapter with the idea |
|---|---|---|
| **cuVSLAM** | Where am I? (from camera pictures) | 25 |
| **nvblox** | What is around me, and where is it free? | 25 |
| **AprilTag** | Where is this printed marker? | 22 |
| **FoundationStereo, ESS** | How far is each point? (from two cameras) | 22 |
| **FoundationPose** | Where exactly does this known object lie, and how is it turned? | 23 |
| **RT-DETR, Grounding DINO, YOLO** | What is in the picture? | 23 |
| **SAM 2, Segformer** | Which pixels belong to it? | 23 |
| **GraspGen** | How could I take it? | 17 |
| **cuMotion** | How does the arm get there? | 44 |
| **TensorRT, Triton** | Run my own network | 46 |

## The elephant in numbers

```python
w, h, hz, cameras = 1920, 1080, 30, 4
picture = w * h * 3
flow = picture * hz * cameras
print(f"one colour picture: {picture / 1e6:.1f} MB;  {cameras} cameras: {flow / 1e6:.0f} MB each second")
for desks in (1, 3, 6):
    copy = flow * desks * 2                                       # each desk: out of the GPU and into it again
    print(f"{desks} programs in a row, each copies in and out: {copy / 1e9:4.1f} GB/s moved for nothing")
note = 64                                                         # bytes: "it stands in place 7"
print(f"sending notes instead: {note * hz * cameras * 6 / 1e3:.0f} kB/s, that is {flow * 12 / (note * hz * cameras * 6):,.0f} times less")
```
```out
one colour picture: 6.2 MB;  4 cameras: 746 MB each second
1 programs in a row, each copies in and out:  1.5 GB/s moved for nothing
3 programs in a row, each copies in and out:  4.5 GB/s moved for nothing
6 programs in a row, each copies in and out:  9.0 GB/s moved for nothing
sending notes instead: 46 kB/s, that is 194,400 times less
```

For years the answer of Isaac ROS to this problem was called **NITROS**: programs in the same process agree on a format, keep the picture on the GPU, and pass only a note. Now ROS 2 itself is learning the trick: since the ROS 2 release *Lyrical* a message may contain a **buffer** that lives somewhere else, and Isaac ROS is moving to it. If you read older pages, you will meet NITROS everywhere. The idea is the same.

For you it means one practical rule: **start the programs that pass pictures to each other in the same container** (a *composable node container*), not as separate programs. Otherwise the elephants are copied again.

## cuVSLAM: where am I?

It takes the pictures of one or more stereo cameras, and a motion sensor if you have one, and says 30 or more times a second where the camera is. It finds little corners, follows them, notices known places again and repairs the map (all from chapter 25).

Three things decide if it works well, and none of them is in the program:

1. **Fast shutter.** Smeared pictures have no corners.
2. **Exact calibration**, and both cameras must shoot at the same moment.
3. **Something to see.** A white corridor is nothing. Two posters help more than any parameter.

## nvblox: what is around me?

A depth camera gives you a cloud of distances, each a bit wrong. Thirty times a second. How do you make one calm surface of it?

Imagine the room as a box full of tiny dice. Each die remembers **one number: how far is the nearest surface?** Plus means in front of it, minus means behind. Each new picture corrects the numbers a little. The surface is where the numbers change from plus to minus. This is a **TSDF** (truncated signed distance field). Its beauty: noise averages itself away.

Here is a TSDF for a single ray that looks at a wall 2.0 m away:

```python
import numpy as np
rng = np.random.default_rng(1)
dice = np.arange(1.0, 3.0, .05) + .025                            # little dice of 5 cm along the ray
def look(n, liars=0.0):
    value, weight = np.zeros_like(dice), np.zeros_like(dice)
    for _ in range(n):
        depth = 2.0 + rng.normal(0, .03)                          # the camera is wrong by about 3 cm
        if rng.random() < liars: depth = rng.uniform(1.2, 2.8)    # sometimes complete nonsense
        d = np.clip(depth - dice, -.15, .15)                      # truncated: only near the surface it counts
        seen = depth - dice > -.15                                # nothing is known behind the wall
        value[seen] = (value[seen] * weight[seen] + d[seen]) / (weight[seen] + 1); weight[seen] += 1
    v = np.where(weight > 0, value, np.nan)
    k = np.flatnonzero((v[:-1] > 0) & (v[1:] <= 0))
    return dice[k[0]] + .05 * v[k[0]] / (v[k[0]] - v[k[0] + 1]) if len(k) else np.nan
for liars in (0, .1):
    for n in (1, 5, 30, 150):
        miss = np.array([look(n, liars) - 2.0 for _ in range(300)])
        print(f"{100 * liars:3.0f}% nonsense, {n:3d} pictures: typical error {1000 * np.nanmedian(np.abs(miss)):5.1f} mm, worst {1000 * np.nanmax(np.abs(miss)):6.0f} mm")
```
```out
  0% nonsense,   1 pictures: typical error  18.5 mm, worst     93 mm
  0% nonsense,   5 pictures: typical error   8.9 mm, worst     43 mm
  0% nonsense,  30 pictures: typical error   3.7 mm, worst     17 mm
  0% nonsense, 150 pictures: typical error   1.7 mm, worst      7 mm
 10% nonsense,   1 pictures: typical error  24.4 mm, worst    788 mm
 10% nonsense,   5 pictures: typical error  11.6 mm, worst    704 mm
 10% nonsense,  30 pictures: typical error   6.3 mm, worst     45 mm
 10% nonsense, 150 pictures: typical error   6.2 mm, worst     21 mm
```

Two lessons. Dice of 5 cm can find a wall to a few **millimetres**, because the numbers in the dice are finer than the dice. And patience helps against nonsense, too, but not completely: with 10% nonsense the last 6 mm stay, however long you look, because the lies do not cancel out. So throw nonsense away *before* it goes into the dice: smeared edges, shiny things, pixels that are too far away.

From the TSDF nvblox makes two things: a coloured mesh for you to look at, and an **ESDF**: for each place the distance to the nearest obstacle. This is exactly what planners want. For a mobile robot it is cut flat and becomes a costmap for Nav2 (chapter 20).

::: warn People leave ghosts
A person walks through the room. The dice remember each step, and the robot sees a wall of ghosts. Therefore nvblox has modes for *people* and for *moving things*: they are recognised in the picture and kept in a second map that forgets quickly. If your robot avoids invisible things, look for ghosts first.
:::

## The first start

*(Release 5.2, December 2026: ROS 2 Lyrical on Ubuntu 24.04, JetPack 7.2 on Jetson. [Live page](https://nvidia-isaac-ros.github.io/).)*

```sh
sudo apt-get install isaac-ros-cli
sudo isaac-ros init docker            # or "venv" or "baremetal"; Docker is the safe choice
isaac-ros activate                    # you are now inside the prepared environment

sudo apt-get install -y ros-lyrical-isaac-ros-cuvslam ros-lyrical-isaac-ros-examples
ros2 launch isaac_ros_examples isaac_ros_examples.launch.py launch_fragments:=cuvslam \
  interface_specs_file:=${ISAAC_ROS_WS}/isaac_ros_assets/isaac_ros_visual_slam/quickstart_interface_specs.json \
  rectified_images:=false
```

In a second window you play a recording (`ros2 bag play …`), and in a third you watch in RViz how the path grows. **Always begin with the recording from the guide, never with your own camera.** If the recording works and your camera does not, you know where the fault is: in the camera, not in the installation.

## The checklist for your own camera

| Check | Command or trick |
|---|---|
| Do pictures arrive, and how often? | `ros2 topic hz /camera/left/image_raw` |
| Are left and right from the same moment? | compare the time stamps in both headers |
| Is the camera model there? | `ros2 topic echo --once /camera/left/camera_info` |
| Is the frame tree complete? | `ros2 run tf2_tools view_frames` |
| Is something silently not connected? | quality-of-service settings: `ros2 topic info -v` (chapter 27) |
| Is the GPU really used? | `tegrastats` on Jetson, `nvidia-smi` on a PC |

## When the boss is a fleet manager

In a warehouse the robot gets its jobs from a central computer. So that machines from different makers understand each other, there is an open standard: **VDA 5050**. The orders travel as small texts (JSON over MQTT). Isaac ROS contains a *mission client* that receives such orders and hands them to Nav2.

```json
{
  "headerId": 12, "timestamp": "2026-05-04T09:12:33.10Z", "version": "2.0.0",
  "manufacturer": "TaraBots", "serialNumber": "bolt-07",
  "orderId": "parcel-4711", "orderUpdateId": 0,
  "nodes": [
    {"nodeId": "shelf-3", "sequenceId": 0, "released": true,  "actions": []},
    {"nodeId": "door-B",  "sequenceId": 2, "released": true,  "actions": []},
    {"nodeId": "ramp-1",  "sequenceId": 4, "released": false, "actions": []}
  ],
  "edges": [
    {"edgeId": "aisle-3", "sequenceId": 1, "released": true,  "startNodeId": "shelf-3", "endNodeId": "door-B", "actions": []},
    {"edgeId": "yard",    "sequenceId": 3, "released": false, "startNodeId": "door-B",  "endNodeId": "ramp-1", "actions": []}
  ]
}
```

The interesting word is **released**. The robot may drive to the door. The rest is only announced ("the horizon"), so that it can plan ahead, but it must wait at the door until a new message releases the ramp. This way two robots never enter the same narrow place (chapter 61).

::: nv From the simulator to the robot without changing a line
Isaac Sim can publish simulated cameras on the same ROS 2 topics as the real robot. So you can test the *whole* chain (camera, cuVSLAM, nvblox, Nav2) against a simulated hall. This is called **software in the loop**. If you even run it on the real Jetson while the world is simulated on a PC, it is **hardware in the loop**.
:::

::: try Only with a laptop
You need no NVIDIA card for the most important lesson: write two small ROS 2 nodes that pass on a big picture. Run them first as two programs, then together in one container with *intra-process communication* switched on. Compare the processor load with `htop`. You have rebuilt the idea of the elephant in the yard.
:::

::: job
**"The robot reacts 300 ms too late. How do you find the reason?"** Measure along the chain, never guess: time stamp of the camera, arrival at each node, exit of each node, command to the motor. Draw it as a bar. Typical culprits: pictures copied between processes, a queue that keeps old pictures (use *keep last 1*), a network that runs on the processor instead of the GPU, exposure that is too long. Repair the longest bar first and measure again.
:::

::: can
- I can say what Isaac ROS adds to ROS 2.
- I can explain the elephant and why pictures should stay on the GPU.
- I can explain a TSDF with dice.
- I can explain "released" in a VDA 5050 order.
:::

::: quiz
Q: What is the difference between cuVSLAM and nvblox?
A: cuVSLAM says where the camera is. nvblox uses this position and depth pictures to build the 3D map of the surroundings.
Q: How can dice of 5 cm find a wall to a few millimetres?
A: Each die stores a distance, not only full or empty. The surface lies where the distance changes its sign, between two dice.
Q: The robot avoids things that are not there. What do you suspect?
A: Ghosts: people or carts that moved through the picture and stayed in the map. Use the mode for moving things.
Q: Your own camera does not work with cuVSLAM. What is the first test?
A: Play the recording from the guide. If this works, the installation is fine and the fault is in the camera, its calibration or its time stamps.
:::
