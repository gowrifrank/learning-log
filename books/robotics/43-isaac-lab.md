# Isaac Lab: a school with 4,096 robots
> One robot learns to walk in years. Four thousand together need an afternoon tea.

::: story A thousand Taras
Tara wants to learn to balance a broom on her hand. It falls after one second. She tries again: ten tries per minute.

Imagine a thousand Taras in a thousand yards. Each evening they put all their tries together in one book, and each morning **every** Tara has read the whole book. After one day they have practised for years.

This is Isaac Lab. The yards are called **environments**, the book is the **policy network**.
:::

Read chapter 31 (reinforcement learning) first. There you built the idea with NumPy. Here you get the machine for it.

## Install and look

*(as of December 2026, Isaac Lab 3.1; see the [live page](https://isaac-sim.github.io/IsaacLab/main/))*

```sh
git clone https://github.com/isaac-sim/IsaacLab.git --branch v3.1.0
cd IsaacLab                                    # they recommend the tool "uv" for the environment
uv run isaaclab train --task Isaac-Cartpole --num_envs 16 --viz newton physics=newton_mjwarp
uv run isaaclab play  --task Isaac-Cartpole --checkpoint latest --viz newton
```

`train` lets the robots learn, `play` shows the result. New since version 3: Isaac Lab also runs **without** Isaac Sim, with the Newton engine and light viewers. With `physics=isaacsim_physx` you take PhysX instead.

::: warn Version 3 turned the quaternions round
Before: **w x y z**. Since version 3: **x y z w**. Old code runs without an error message, and the robot lies on its side. Compare the order before you copy anything.
:::

## The words of Isaac Lab

| Word | Meaning | In Tara's yard |
|---|---|---|
| **Environment** (env) | one copy of the world | one yard |
| **num_envs** | how many copies | a thousand yards |
| **Scene** | what is in it: floor, robot, things, sensors | broom, hand, floor |
| **Observation** | what the policy may see | angle and speed of the broom |
| **Action** | what it may do | move the hand |
| **Reward** | points per step | broom upright: +1 |
| **Termination** | early end | broom fell |
| **Time-out** | end because time is over | the bell rings |
| **Event** | change at the start or on the way | today the broom is heavier |
| **Curriculum** | harder when it goes well | longer broom, wind |
| **Decimation** | physics steps per decision | look only every fourth moment |

::: key
**Fallen** and **time is over** are not the same! After a fall there is nothing more to win. At time-out the broom still stands and would have earned more. The learning method must know the difference, and that is why Isaac Lab always returns **two** lists.
:::

## Two styles to describe a task

| | **Direct** | **Manager-based** |
|---|---|---|
| How | one class, you write the functions | a list of building blocks in a configuration |
| Good for | learning, special things, full control | large projects, changing parts quickly |
| Feels like | writing | building with bricks |

We take *direct*, because you see everything.

## Building the environment, piece by piece

The task **cartpole**: a cart on a rail with a pole standing on it. The code below follows the official example (BSD-3 licence), shortened.

### 1. The configuration: all numbers in one place

```py
import math
from isaaclab.envs import DirectRLEnvCfg
from isaaclab.utils import configclass

@configclass
class CartpoleEnvCfg(DirectRLEnvCfg):
    decimation = 2                 # one decision = 2 physics steps
    episode_length_s = 5.0         # then the bell rings
    action_space = 1               # push the cart left or right
    observation_space = 4          # cart place, pole angle, both speeds
    state_space = 0                # extra knowledge only for the teacher: none
    action_scale = 100.0           # network says -1 … 1, the motor gets newtons
    max_cart_pos = 3.0
    initial_pole_angle_range = (-0.25 * math.pi, 0.25 * math.pi)
    rew_scale_alive = 1.0          # the points
    rew_scale_terminated = -2.0
    rew_scale_pole_pos = -1.0
    rew_scale_cart_vel = -0.01
    rew_scale_pole_vel = -0.005
    # plus: simulation settings and the scene (floor, light, robot, number of copies, distance)
```

### 2. What the robot does

```py
class CartpoleEnv(DirectRLEnv):
    def _pre_physics_step(self, actions):               # once per decision
        self.actions = self.action_scale * actions

    def _apply_action(self):                            # in each physics step (decimation times)
        self.cartpole.set_joint_effort_target_index(target=self.actions, joint_ids=self._cart_dof_idx)
```

### 3. What it sees

```py
    def _get_observations(self):
        obs = torch.cat((self.joint_pos[:, self._cart_dof_idx], self.joint_pos[:, self._pole_dof_idx],
                         self.joint_vel[:, self._cart_dof_idx], self.joint_vel[:, self._pole_dof_idx]), dim=-1)
        return {"policy": obs}                          # shape: (number of robots, 4)
```

Look at the colon in `[:, …]`. It means **all robots at once**. There is no loop over robots anywhere. A `for env in range(4096)` would destroy all speed.

### 4. What is good

```py
    def _get_rewards(self):
        alive   = self.cfg.rew_scale_alive * (1.0 - self.reset_terminated.float())
        fallen  = self.cfg.rew_scale_terminated * self.reset_terminated.float()
        upright = self.cfg.rew_scale_pole_pos * torch.sum(torch.square(pole_angle), dim=-1)
        calm    = self.cfg.rew_scale_pole_vel * torch.sum(torch.abs(pole_speed), dim=-1)
        return (alive + fallen + upright + calm) * self.step_dt
```

### 5. When it ends

```py
    def _get_dones(self):
        time_out = self.episode_length_buf >= self.max_episode_length
        fallen = torch.any(torch.abs(self.joint_pos[:, self._cart_dof_idx]) > self.cfg.max_cart_pos, dim=1)
        return fallen, time_out                         # two lists, never mixed up
```

### 6. A new start, only for those who ended

```py
    def _reset_idx(self, env_ids):                      # env_ids: for example [3, 77, 1024]
        super()._reset_idx(env_ids)
        joint_pos = self.cartpole.data.default_joint_pos.torch[env_ids].clone()
        joint_pos[:, self._pole_dof_idx] += sample_uniform(*self.cfg.initial_pole_angle_range, ...)
        # write place and speed back into the simulation, only for these robots
```

Here lies the most beautiful trick: robot 77 falls and starts again **while the others simply carry on**. Nobody waits.

## The same thing in NumPy, really running

You need no graphics card to understand it. Here is a complete mini Isaac Lab with 512 carts: the same six functions, plus a simple learning method (try random changes, keep the best, called the *cross-entropy method*).

```python
import numpy as np
rng = np.random.default_rng(0)
class CartpoleEnv:
    dt, max_steps, max_cart, push = .02, 250, 2.4, 10.0
    def __init__(self, n): self.n = n; self.s = np.zeros((n, 4)); self.t = np.zeros(n, int); self.reset(np.arange(n))
    def reset(self, ids): self.s[ids] = rng.uniform(-.2, .2, (len(ids), 4)); self.t[ids] = 0      # only these robots
    def observations(self): return self.s.copy()
    def step(self, action):
        x, v, a, w = self.s.T; F = self.push * np.clip(action, -1, 1); sin, cos = np.sin(a), np.cos(a)
        tmp = (F + .05 * w**2 * sin) / 1.1
        aa = (9.81 * sin - cos * tmp) / (.5 * (4/3 - .1 * cos**2 / 1.1)); xa = tmp - .05 * aa * cos / 1.1
        self.s += np.stack([v, xa, w, aa], 1) * self.dt; self.t += 1
        fallen = (abs(self.s[:, 2]) > .6) | (abs(self.s[:, 0]) > self.max_cart)
        time_out = self.t >= self.max_steps
        reward = 1.0 - self.s[:, 2]**2 - .01 * abs(self.s[:, 1])
        return reward, fallen, time_out
def score(weights, repeats=8):
    """each row of weights is one policy; it is tried in several yards at the same time"""
    n = len(weights); env = CartpoleEnv(n * repeats); W = np.repeat(weights, repeats, 0)
    total = np.zeros(env.n); alive = np.ones(env.n, bool)
    for _ in range(env.max_steps):
        r, fallen, _ = env.step((env.observations() * W).sum(1)); total += r * alive; alive &= ~fallen
    return total.reshape(n, repeats).mean(1), alive.reshape(n, repeats).mean(1)
mean, spread = np.zeros(4), np.ones(4) * 3
for generation in range(8):
    tries = rng.normal(mean, spread, (64, 4)); points, _ = score(tries)          # 64 policies x 8 yards = 512 carts
    best = tries[np.argsort(points)[-8:]]; mean, spread = best.mean(0), best.std(0) + .05
    p, up = score(mean[None], 256)
    print(f"generation {generation + 1}: points {p[0]:5.1f} of 250, still upright after 5 s: {up[0]:6.1%}")
print("learned weights (cart, cart speed, angle, angle speed):", np.round(mean, 1))
```
```out
generation 1: points 161.3 of 250, still upright after 5 s:  10.9%
generation 2: points 248.7 of 250, still upright after 5 s: 100.0%
generation 3: points 249.2 of 250, still upright after 5 s: 100.0%
generation 4: points 249.4 of 250, still upright after 5 s: 100.0%
generation 5: points 249.5 of 250, still upright after 5 s: 100.0%
generation 6: points 249.6 of 250, still upright after 5 s: 100.0%
generation 7: points 249.6 of 250, still upright after 5 s: 100.0%
generation 8: points 249.7 of 250, still upright after 5 s: 100.0%
learned weights (cart, cart speed, angle, angle speed): [-0.2  2.5  6.6  3.3]
```

Look at the learned weights: the angle and its speed count most. The computer has found a **PD controller** (chapter 15) by itself.

## The training libraries

| Library | Short |
|---|---|
| **rsl_rl** | small and fast, from ETH Zurich, standard for walking robots |
| **rl_games** | very fast, many options |
| **skrl** | clear code, PyTorch and JAX |
| **Stable-Baselines3** | easiest for beginners, slower with thousands of environments |

They mostly use **PPO** (chapter 31). Change the library without changing your task: that is the advantage of the fixed interface.

```sh
uv run isaaclab train --task=Isaac-Cartpole-Direct --rl_library rl_games
tensorboard --logdir logs          # look at the curves in the browser
```

## Which curves do you look at?

| Curve | Healthy | Sick |
|---|---|---|
| Mean reward | rises, then flat | falls suddenly: learning rate too high |
| Episode length | becomes longer (for balance tasks) | stays at 20 steps: the robot falls at once |
| Single reward terms | the task term grows | only a side term grows: the robot cheats |
| Action noise (std) | becomes slowly smaller | explodes, or is zero after 50 rounds |
| Steps per second | constant, high | falls: something runs on the CPU |

::: warn The robot is a lawyer
It reads your reward word for word. "Move the cup upwards" → it throws the cup. "Be fast" → it falls forward, because falling is fast. After each training **watch a video**, not only the curve. Then ask: "How would a lazy lawyer get points here?"
:::

## From walking to grasping: what else is inside

- **Terrain generator**: stairs, stones, slopes, with a curriculum.
- **Height scanner, ray caster, cameras, contact sensors** for thousands of robots.
- **Actuator models**: from an ideal motor to a small network that was learned from a real motor.
- **Mimic**: turns 10 demonstrations into 1,000 (chapter 32).
- **Teleoperation**: keyboard, 3D mouse, gamepad, XR headset.
- **Teacher and student**: the teacher knows the true friction, the student sees only cameras and learns from the teacher.
- **Export**: policy as ONNX or TorchScript for the robot (chapter 46).

## A plan for your first own task

1. Let an existing task run, change **one** number (weight of the pole) and look at what happens.
2. Build a scene with your robot. **Do not train yet.** Send zeros. Does it stand still?
3. Send random actions. Nothing explodes?
4. A hand-written controller as a comparison. Is the task solvable at all?
5. Smallest reward with two terms. 512 robots. Ten minutes.
6. Watch the video. Then add one term at a time.
7. Only at the end: randomisation, 4,096 robots, a long night.

::: job
**"Your policy does not learn. In which order do you search?"** (1) Is the task solvable, by hand? (2) Observations: right scale, no NaN, does it contain the goal? (3) Actions: does +1 move the right joint in the right direction? (4) Rewards: size of each term printed. (5) Resets: does each environment start legally? (6) Terminated and time-out not mixed up? (7) Only then learning rate and network.

**"Why does it need the GPU for physics and learning?"** Observations and actions stay in VRAM as tensors. No bus, so 100,000 steps per second and more instead of a few thousand.
:::

::: can
- I can explain environment, decimation, termination and time-out.
- I can name the functions of a direct environment and their order.
- I can write observations and rewards without a loop over robots.
- I can recognise a cheating policy.
:::

::: quiz
Q: What is decimation?
A: The number of physics steps per decision of the policy. With physics at 200 Hz and decimation 4 the policy runs at 50 Hz.
Q: Why does _get_dones return two lists?
A: "Fallen" and "time is over" are counted differently: after a time-out the future would still have had value.
Q: Why must no loop over the robots appear?
A: It would run on the CPU one by one. Tensor operations handle all robots at the same time.
Q: What does _reset_idx receive?
A: The numbers of the environments that have ended. Only these are set back.
Q: Your robot gets many points but does nonsense. What happened?
A: It found a gap in the reward (reward hacking). Watch the video, close the gap.
:::
