# Drones, part 2: from hovering to a real job
> Paths through the air, autopilots, flying without GPS, long range, batteries, and the rules.

::: story The letter to grandmother
"Can Bolt fly a letter to grandmother?" asks Tara. "It is only four kilometres!"

Grandfather takes a sheet. "How long does the battery last? What if it rains? Where is the power line? Who looks out for the helicopter of the hospital? May we do that at all? And where does it land, with her dog in the garden?"

Tara sighs. "Flying was the easy part."

"Always," says grandfather. "Flying is chapter 58. A *mission* is chapter 59."
:::

## The battery puzzle

A bigger battery gives a longer flight. It is also heavier, so the drone needs more power. Where is the best point? The power to hover grows with weight to the power of 1.5:

```python
import numpy as np
def minutes(battery, rest=1.0, wh_per_kg=180, disc=0.20, good=0.55):
    m = rest + battery                          # kg; disc = area of all propellers together in m²
    power = (m * 9.81) ** 1.5 / np.sqrt(2 * 1.2 * disc) / good
    return 60 * 0.8 * battery * wh_per_kg / power, power            # use only 80% of the battery
for b in (0.2, 0.5, 1.0, 2.0, 3.0, 5.0):
    t, p = minutes(b)
    print(f"battery {b:.1f} kg: {t:5.1f} min with {p:4.0f} W")
```
```out
battery 0.2 kg:  16.3 min with  106 W
battery 0.5 kg:  29.2 min with  148 W
battery 1.0 kg:  37.9 min with  228 W
battery 2.0 kg:  41.2 min with  419 W
battery 3.0 kg:  40.2 min with  645 W
battery 5.0 kg:  36.5 min with 1185 W
```

Twice the weight of everything else is the best possible, and more makes it *worse*. Long before that point each extra kilogram brings little. And with a parcel on board the time gets shorter again. **Large, slow propellers help more than large batteries**: try `disc=0.40`.

## Smooth paths

A drone cannot jump from one tilt to another. Tilt belongs to acceleration, so turning belongs to the *change* of acceleration. A path for a drone must therefore be smooth up to the fourth derivative. Such paths are called **minimum snap** (snap is what comes after jerk).

The beautiful property behind it is **differential flatness**, a hard name for a friendly fact: if you know the path of the middle point and the direction of the nose, you can *calculate* everything else, tilt, lift, turning speed, without a simulation.

```python
for v, r in ((3, 5), (6, 5), (10, 5), (15, 10)):                    # flying a circle
    a = v * v / r                                                   # acceleration toward the middle
    print(f"{v:2d} m/s, circle of {r:2d} m: tilt {np.degrees(np.arctan2(a, 9.81)):3.0f}°, lift {np.hypot(a, 9.81) / 9.81:.1f} × weight")
```
```out
 3 m/s, circle of  5 m: tilt  10°, lift 1.0 × weight
 6 m/s, circle of  5 m: tilt  36°, lift 1.2 × weight
10 m/s, circle of  5 m: tilt  64°, lift 2.3 × weight
15 m/s, circle of 10 m: tilt  66°, lift 2.5 × weight
```

A camera drone has motors for about 2 × its weight. A racing drone has 5 × and more. Now you can say which circle each of them can fly, before you try it.

## Do not write an autopilot. Use one

Two large open projects fly in hundreds of thousands of machines:

| | PX4 | ArduPilot |
|---|---|---|
| Good for | research, companies, ROS 2 | everything that moves: planes, boats, rovers, submarines |
| Licence | BSD: free also in closed products | GPL: changes that you give away must be open |
| Talks to a companion computer | yes, ROS 2 through *uXRCE-DDS*, and MAVLink | yes, MAVLink and ROS 2 |

The usual split has a strict small computer and a clever big one, like in the humanoid:

```flow
Companion computer | Jetson: camera, map, planning, AI
Autopilot | small board: estimation, control, safety, 1,000 Hz
Motors | electronic speed controllers
```

Clever code may crash. The autopilot must not. If the big computer is silent, the autopilot takes over: hold, land, or fly home. This is called **offboard control with a failsafe**. In a ROS 2 node it looks like this (names of the topics change a little between versions, so look into the guide for yours):

```py
# send wishes to PX4 at 20 Hz or so; when they stop, the autopilot leaves this mode by itself
self.mode = self.create_publisher(OffboardControlMode, "/fmu/in/offboard_control_mode", 10)
self.goal = self.create_publisher(TrajectorySetpoint, "/fmu/in/trajectory_setpoint", 10)

def tick(self):
    now = self.get_clock().now().nanoseconds // 1000            # PX4 counts in microseconds
    self.mode.publish(OffboardControlMode(position=True, timestamp=now))
    self.goal.publish(TrajectorySetpoint(position=[0.0, 0.0, -5.0], yaw=0.0, timestamp=now))   # 5 m UP
```

::: warn Minus five is up
PX4 counts x to the north, y to the east and z **down** (NED). ROS counts x forward or east, y left or north and z **up** (ENU). A drone that gets `+5` where it needs `−5` flies into the ground with full trust. Convert at one single place in your code, and test it with a printed value first.
:::

## Without GPS

In a house, a tunnel or a forest there is no GPS. Then the drone must see where it is:

- **Visual-inertial odometry (VIO)**: camera + gyro. Points in the picture move; from it follows how the camera moved (chapters 22 to 25). Small and light, and the standard for indoor drones.
- **Laser SLAM**: for larger drones in mines and tunnels.
- **Optical flow + distance sensor**: speed over the ground only, cheap, good enough for hovering.

VIO dislikes white walls, darkness, fast turns and strong vibration. When it gets lost, a good drone does not guess. It brakes, goes to pure gyro flight and comes down slowly.

## Not only quadcopters

| Kind | Flies | Stands in the air | Good for |
|---|---|---|---|
| Quadcopter | 20 to 40 min | yes | pictures, inspection |
| Six or eight rotors | shorter, stronger | yes | heavy loads, one motor may fail |
| Fixed wing (plane) | hours | no | maps of large areas |
| **VTOL**: starts like a helicopter, flies like a plane | an hour and more | yes, a short time | deliveries over distance |
| Flapping wings | minutes | some | research; quiet, bird-like |
| Balloon, airship | days | yes | slow watching, shows |

A wing carries the weight almost for free as long as air flows over it. That is why a plane with the same battery flies five to ten times as far as a quadcopter.

## Learning to fly

- **Reinforcement learning flies races.** In 2023 a drone from the University of Zurich beat human champions in a real race, using only its own camera and computer. The policy was trained in simulation, with corrections learned from real flights.
- A learned policy directly gives lift and turning speeds, and may use the motors up to their limit. Classic planners keep a reserve.
- Good first projects: hover, fly through a gate, land on a moving platform.
- The three sim-to-real troubles of drones: **motor delay, battery voltage that sinks during the flight, and air that behaves strangely near walls.**

## A mission is a list of "what if"

| What if … | Plan |
|---|---|
| radio lost for 2 s | go on; after 10 s fly home |
| GPS jumps by 30 m | do not believe it (outlier test, chapter 24); use VIO |
| battery at 30% | go home now; count the wind on the way back |
| a person below | do not land there; second landing place |
| motor broken | six rotors: land; four rotors: parachute, or a controlled spin |
| helicopter near | go down, land |

**Geofence** is an invisible cage: a list of corners that the drone never leaves, checked by the autopilot and not by the clever computer.

## The rules

Drones share the sky with people. In nearly every country: registration, a maximum height (often 120 m or 400 feet), keep the drone in sight, distance to airports and crowds, sometimes an exam and insurance. The rules differ and change. **Read the page of your country's aviation authority before the first flight**, also for a small drone, also on your own field.

::: nv
Synthetic pictures are worth gold here: crashes, power lines and birds are rare in real data and easy to create in Isaac Sim (chapter 41). A Jetson Orin Nano or NX is a typical companion computer for drones, because each gram and each watt costs flight time. Isaac ROS brings GPU-accelerated visual odometry (cuVSLAM) that also works on flying robots; test it with your own vibration.
:::

::: job
**"Design a drone that inspects wind turbines."** Start with the customer: which damage must be seen, how small? From it follow camera, distance and speed. Then: path around the blade, distance control with laser in place of GPS, wind limit, battery changes, what happens when the radio is lost behind the tower, how pictures become a report. Name the first test: one turbine that stands still, on a calm day, with a pilot who can take over.
:::

::: can
- I can explain why a bigger battery helps only up to a point.
- I can explain the split between autopilot and companion computer.
- I can explain NED and ENU and the mistake that kills drones.
- I can write a "what if" table for a mission.
:::

::: quiz
Q: At which battery weight does an ideal drone hover longest?
A: When the battery weighs twice as much as everything else together.
Q: Why must the failsafe live in the autopilot and not in the companion computer?
A: The companion computer runs complicated code that can crash or be late. The autopilot is small, tested and independent.
Q: Your code asks PX4 for z = +5. What happens?
A: z points down, so the drone tries to go 5 m below the start: into the ground.
Q: Why does a plane fly much longer than a quadcopter with the same battery?
A: The wing makes lift from the forward speed with little power, while the quadcopter must carry its full weight with its propellers.
Q: What does a drone do when the visual odometry gets lost?
A: Brake, trust gyro and accelerometer for a short time, and come down slowly or change to another source such as GPS.
:::
