# GPUs, CUDA and Warp
> One brilliant professor, or ten thousand schoolchildren? It depends on the homework.

::: story Ten thousand little sums
Tara's teacher must add up 10,000 small sums. The professor next door is a genius. He needs one second per sum: almost three hours.

Tara has another idea. The whole city's schoolchildren sit in the stadium: 10,000 children. Each gets **one** sum. A whistle. Ten seconds later everything is done, although each child is ten times slower than the professor.

But ask the stadium to write **one novel**, and it does not help at all.
:::

The professor is the **CPU**. The stadium is the **GPU**.

| | CPU | GPU |
|---|---|---|
| Workers | 8 to 64 strong ones | thousands of simple ones |
| Good at | different things, one after another, with many "ifs" | the same thing on much data |
| Robot examples | state machine, drivers, safety logic | images, neural networks, thousands of simulated robots |
| Bad at | a million pixels, each the same | one small sum (the trip there costs more) |

## The words you need

- **Kernel**: the note with the task that each child gets. A small function that runs many times at once.
- **Thread**: one child. It knows its **number** and takes "its" piece of data.
- **Block**: a group of children at one table, who can share a small table memory.
- **VRAM**: the GPU's own memory. Data must be brought there first.
- **Transfer**: the bus from the CPU to the GPU. Slow. A classic beginner's error is to drive the bus on every step.
- **SIMT**: "same instruction, many threads". All children do the same step; those who have an "else" wait.

```flow
CPU memory | your NumPy array
Copy | over PCIe, slow
GPU memory | VRAM, very fast
Kernel | thousands of threads
Copy back | only the result
```

::: key
**Three rules for GPU speed**: (1) much equal work, (2) leave the data on the GPU, (3) neighbours in memory should be needed together.
:::

## How much faster can it get? Amdahl's law

If 90% of a program is made infinitely fast, the other 10% remain. So it is at most ten times faster.

```formula
speed-up = 1 / ( (1 − p) + p / s )
```

`p` is the share that you speed up, `s` is how much faster that share gets.

```python
def speedup(p, s): return 1 / ((1 - p) + p / s)
for p in (.50, .90, .99, .999):
    print(f"{p:6.1%} of the work on the GPU, there 100x faster -> whole program {speedup(p, 100):5.1f}x faster")
```
```out
 50.0% of the work on the GPU, there 100x faster -> whole program   2.0x faster
 90.0% of the work on the GPU, there 100x faster -> whole program   9.2x faster
 99.0% of the work on the GPU, there 100x faster -> whole program  50.3x faster
 99.9% of the work on the GPU, there 100x faster -> whole program  91.0x faster
```

This is why robot teams bring the **whole** loop to the GPU: physics, observations, rewards and learning. One small part that stays on the CPU spoils everything. It is also the main idea of Isaac Lab (chapter 43).

## Feel it without a GPU

NumPy already works a bit like a kernel: one instruction for a whole array. Compare "one by one" with "all at once".

```python
import numpy as np
rng = np.random.default_rng(0)
pos = rng.normal(0, 1, (4096, 3)); vel = np.zeros((4096, 3))      # 4096 little balls
def one_by_one(pos, vel, dt=.01):
    pos, vel = pos.copy(), vel.copy()
    for i in range(len(pos)):                                      # the professor
        vel[i, 2] -= 9.81 * dt
        pos[i] += vel[i] * dt
        if pos[i, 2] < 0: pos[i, 2] = 0; vel[i, 2] *= -.5
    return pos, vel
def all_at_once(pos, vel, dt=.01):                                 # the stadium
    vel = vel + np.array([0, 0, -9.81]) * dt
    pos = pos + vel * dt
    below = pos[:, 2] < 0                                          # a mask instead of an "if"
    vel[below, 2] *= -.5; pos[below, 2] = 0
    return pos, vel
a, b = one_by_one(pos, vel), all_at_once(pos, vel)
print("same positions:", np.allclose(a[0], b[0]), "| same speeds:", np.allclose(a[1], b[1]))
```
```out
same positions: True | same speeds: True
```

The important trick is the **mask**: instead of asking each ball "are you below the floor?" with an `if`, we compute a list of yes/no and change only those. Think in masks, and GPU code becomes easy.

## CUDA in ten lines

CUDA is NVIDIA's way to write kernels, mostly in C++. You should be able to *read* this:

```cpp
// each thread adds one pair of numbers
__global__ void add(const float* a, const float* b, float* c, int n) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;   // my number in the stadium
    if (i < n) c[i] = a[i] + b[i];
}
// start: enough blocks of 256 threads for n numbers
add<<<(n + 255) / 256, 256>>>(a, b, c, n);
```

- `__global__` = "this function is a kernel".
- `blockIdx`, `blockDim`, `threadIdx` = table number, table size, seat.
- `<<<blocks, threads>>>` = how many tables, how many seats per table.
- `if (i < n)` protects the end: the last table is not always full.

You rarely write this yourself. PyTorch, TensorRT, cuRobo and others bring thousands of finished kernels. But questions about it are popular, because they show whether you know *why* something is fast.

## Warp: kernels in Python

**Warp** turns Python functions into GPU kernels (and also into fast CPU code). It has vectors, quaternions, meshes, ray casts and, best of all, **gradients**. The physics engine Newton and parts of Isaac Lab are written with it.

```sh
pip install warp-lang        # Python 3.11 or newer; also runs without an NVIDIA card, on the CPU
```

```py
import warp as wp

@wp.kernel
def fall(pos: wp.array[wp.vec3], vel: wp.array[wp.vec3], dt: float):
    i = wp.tid()                                   # which thread am I?
    v = vel[i] + wp.vec3(0.0, 0.0, -9.81) * dt
    p = pos[i] + v * dt
    if p[2] < 0.0:                                 # here an "if" is allowed
        p = wp.vec3(p[0], p[1], 0.0)
        v = wp.vec3(v[0], v[1], -0.5 * v[2])
    vel[i] = v
    pos[i] = p

n = 100_000
pos = wp.full(n, wp.vec3(0.0, 0.0, 1.0), dtype=wp.vec3)
vel = wp.zeros(n, dtype=wp.vec3)
for step in range(200):
    wp.launch(fall, dim=n, inputs=[pos, vel, 0.01])
print(pos.numpy()[0])                              # .numpy() waits for the GPU and copies the result
```

Compare it with the CUDA code: `wp.tid()` is the seat number, `wp.launch(…, dim=n)` fills the stadium. The type hints are not decoration here; Warp needs them to build the kernel.

::: warn Two threads, one box
Kernels run at the same time and in no fixed order. If two threads write into the same place, one result is lost. For sums use an atomic operation (`wp.atomic_add`). For movements, read from "state 0" and write into "state 1", then swap: exactly what Newton does in chapter 42.
:::

### Gradients: run the film backwards

Warp can record a calculation on a **tape** and then run it backwards. It tells you: *how would the result change if I turned this input a little?* That is the same trick with which neural networks learn (chapter 30), only for physics. This small example follows the Warp documentation:

```py
import warp as wp

@wp.kernel
def curve(x: wp.array[float], y: wp.array[float]):
    i = wp.tid()
    y[i] = x[i] ** 2.0 + 3.0 * x[i] + 1.0

x = wp.array([1.0, 2.0, 3.0], dtype=float, requires_grad=True)
y = wp.zeros_like(x)
with wp.Tape() as tape:
    wp.launch(curve, dim=x.shape, inputs=[x], outputs=[y])
tape.backward(grads={y: wp.ones_like(y)})
print(x.grad)                                      # [5. 7. 9.], the slope 2x + 3
```

With it you can ask: "Which push brings the ball exactly into the basket?", and simply follow the slope. This is called **differentiable simulation**.

## Sharing data without the bus

PyTorch, Warp and the simulator can look at **the same VRAM** without copying: `wp.from_torch(t)` and `wp.to_torch(a)`. The common standard for this is called **DLPack**. It is the reason that thousands of simulated robots and the neural network can live together on one card.

## How to find out what is slow

1. `nvidia-smi`: how full is the memory, how busy is the card?
2. Measure with a stopwatch, but **wait for the GPU first** (`torch.cuda.synchronize()`, `wp.synchronize()`). Without waiting you measure only how fast you gave the order.
3. `torch.profiler` for networks, **Nsight Systems** for the whole time line, **Nsight Compute** for one kernel.
4. Look for: many small copies, waiting GPU, tiny batches, `.cpu()` or `.item()` in the inner loop.

::: job
**"The GPU shows 30% load. What do you do?"** Look at the time line first. Usually the GPU is *waiting*: data loading on the CPU, copies in each step, small batches, or a Python loop with `.item()`. Move the data loading to several workers, keep data on the card, enlarge batches, combine operations. Only then optimise kernels.

**"When is a GPU the wrong choice?"** Little data, many different branches, or hard timing below a millisecond, as in the motor loop.
:::

::: nv
Useful names around CUDA: **cuBLAS** (matrices), **cuDNN** (layers of networks), **NCCL** (many GPUs talk to each other), **CV-CUDA** and **VPI** (images), **nvblox** (3D maps), **cuVSLAM** (own position), **CuPy** (NumPy on the GPU, community project). They all are stadiums with a ready-made note.
:::

::: can
- I can explain CPU and GPU with the stadium.
- I can read a ten-line CUDA kernel.
- I can write a Warp kernel and know what `wp.tid()` is.
- I can calculate Amdahl's law and say why the whole loop belongs on the GPU.
:::

::: quiz
Q: What is a kernel?
A: A small function that thousands of threads run at the same time, each with its own piece of data.
Q: 95% of your program becomes 1,000 times faster. How much faster is the program at most?
A: A little under 20 times, because 5% stay as slow as before.
Q: Why does a stopwatch often show wrong GPU times?
A: The CPU only gives the order and goes on. You must wait for the GPU before you stop the watch.
Q: What does a mask do?
A: It marks with yes/no which elements are to be changed, so that no "if" per element is needed.
Q: What does wp.Tape record, and for what?
A: The launched kernels, so that gradients can be calculated backwards.
:::
