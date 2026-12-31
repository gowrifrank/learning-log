# The workshop: Linux, Git, Docker, C++
> Every craftsman has a workbench. This is yours. It is worth more than any single tool on it.

::: story The messy bench
Bolt is broken. Tara looks for the small screwdriver. It is under the glue. The glue is open. The screws from yesterday are mixed with the screws from today.

Grandfather says nothing. He takes a board and draws the outline of each tool on it. Now everybody sees at once what is missing. "Ten minutes," he says, "for the rest of your life."
:::

## Linux: the language of robots

Nearly all robots run on Linux, mostly Ubuntu. You need about twenty commands. Here are the ones that save robots:

| Command | Does | You use it when |
|---|---|---|
| `ls`, `cd`, `pwd` | look, go, where am I | always |
| `cat`, `less`, `tail -f log.txt` | read a file, follow a growing file | something goes wrong **now** |
| `grep -r "timeout" src/` | find a word in all files | "where is this written?" |
| `find . -name "*.usd"` | find files | lost files |
| `ps aux`, `top`, `htop` | what is running? | the PC is slow |
| `nvidia-smi` | the same for the GPU | memory full? |
| `kill 1234` | stop a program | it hangs |
| `df -h`, `du -sh *` | how full is the disk? | strange errors: often a full disk |
| `ssh robot@192.168.1.20` | sit at the robot's computer from here | always, in a real job |
| `scp file robot@…:` | copy to the robot | new version |
| `journalctl -u myrobot` | diary of a service | it did not start this morning |
| `ip a`, `ping` | network | "the robot is not there" |

The **pipe** `|` joins small tools like Lego:

```sh
# the 5 most frequent errors of today's log
grep ERROR robot.log | cut -d' ' -f3- | sort | uniq -c | sort -rn | head -5
```

*Take the lines with ERROR, cut off the time, sort, count equal ones, sort by number, show five.* One line instead of a program.

::: tip Three habits of professionals
Read the **first** error, not the last one. Copy the exact message. Change **one** thing at a time.
:::

## Git: a time machine for work

```flow
Edit | change files
git add | put them on the plate
git commit | take a photo, with a sentence
git push | send the photos to the server
```

A **branch** is a side road: try something there, and if it is good, join it with the main road by a **pull request**, in which colleagues read your change. A good commit message says *why*: "Lower gripper speed: cups slipped above 0.3 m/s", not "fix".

```sh
git switch -c softer-grip          # a new side road
git add gripper.py
git commit -m "Close the gripper more slowly: glasses slipped above 0.3 m/s"
git push -u origin softer-grip
git bisect start                   # find by halving which commit broke it
```

`git bisect` is magic: 1,000 commits, one of them broke the robot. It asks you 10 questions ("good or bad?") and names the guilty one. That is binary search.

## Docker: the kitchen in a box

"It works on my computer!" The most famous sentence in software. **Docker** packs the program *with its whole kitchen*: the right Ubuntu, libraries, versions. The box (container) runs the same on your PC, a server and the robot.

```docker
FROM ros:jazzy
RUN apt-get update && apt-get install -y ros-jazzy-nav2-bringup
COPY . /ws/src/my_robot
RUN . /opt/ros/jazzy/setup.sh && cd /ws && colcon build
CMD ["bash", "-c", ". /ws/install/setup.sh && ros2 launch my_robot start.launch.py"]
```

*Start from a picture with ROS inside, add what we need, copy our code, build it, say what runs at the start.* An **image** is the recipe with all ingredients frozen; a **container** is a running meal.

```sh
docker build -t my-robot:1.4 .
docker run --rm -it --gpus all --network host my-robot:1.4
```

`--gpus all` lets it use the graphics card, `--network host` lets ROS talk to other machines. NVIDIA publishes ready images on **NGC**, for example for Isaac Sim, Isaac Lab and Isaac ROS.

## C++ in one evening

Python is comfortable. C++ is **quick and on time**. Drivers, controllers, simulators and ROS packages are written in it. You do not need to be a master at first, but you must be able to read it.

```cpp
#include <vector>
#include <iostream>

struct Joint { double angle; double speed; };          // a small box with two numbers

double torque(const Joint& j, double goal, double kp, double kd) {   // & = look, do not copy
    return kp * (goal - j.angle) - kd * j.speed;
}

int main() {
    std::vector<Joint> arm(7, Joint{0.0, 0.0});
    for (const auto& j : arm)
        std::cout << torque(j, 0.5, 80.0, 4.0) << "\n";
}
```

| Python | C++ | Why |
|---|---|---|
| `x = 5` | `int x = 5;` | the computer must know the type before it runs |
| indentation | `{ }` and `;` | |
| `def f(a):` | `double f(double a)` | types for inputs and output |
| names are labels | values are boxes; `&` is a second name, `*` an address | copying big things is slow |
| garbage is collected | memory belongs to somebody: `std::unique_ptr`, `std::vector` | no surprise pauses |
| `python x.py` | first compile, then run | mistakes are found early |

The most important modern idea is **RAII**: *who opens it, closes it, automatically at the end of the block.* So never write `new` and `delete` yourself; let containers and smart pointers do it.

```sh
g++ -O2 -std=c++20 -Wall arm.cpp -o arm && ./arm       # -O2: make it quick, -Wall: warn me
```

Bigger projects use **CMake**, which writes the build recipe for each system. ROS 2 uses CMake below `colcon build`.

::: key
Linux to live in, Git to remember, Docker to share, Python to think, C++ to be on time.
:::

::: nv
NVIDIA's robotics tools show the same split. You steer Isaac Sim, Isaac Lab and Warp from **Python**; their engines below are **C++** and CUDA. Isaac ROS packages are ROS 2 nodes in C++ that you start from Python launch files, inside **Docker**, on **Linux**. Learn Python first, C++ close behind, and live in Linux from the first day.
:::

::: job
**"A program on the robot gets slower each hour. What do you do?"** `top` and `nvidia-smi`: is memory growing (leak)? temperature (throttling)? disk full of logs? queue that grows? Then log memory per minute, find the part by switching off halves, and use a profiler. The order *look → halve → prove* is what they want to hear.
:::

::: can
- I can move around in Linux and follow a log.
- I can make a branch, commit and push with a good message.
- I can say what an image and a container are.
- I can read a small C++ program and explain `const &`.
:::

::: quiz
Q: What does tail -f do?
A: It shows the end of a file and keeps showing new lines as they arrive.
Q: How many questions does git bisect need for 1,000 commits?
A: About 10, because it halves each time.
Q: What is the difference between an image and a container?
A: The image is the frozen package; the container is a running copy of it.
Q: Why do controllers use C++ and not Python?
A: Speed, and above all predictable timing without sudden pauses.
Q: What does const Joint& mean?
A: A look at the original Joint without a copy, and a promise not to change it.
:::
