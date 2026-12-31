# Jetson: moving the brain into the robot
> Training happens in a palace. Working happens in a rucksack.

::: story The suitcase
Tara goes on a trip for a week. On the bed lies everything she likes. In front of the bed stands a very small suitcase.

She rolls the trousers instead of folding them. She takes one book and not five. The thick coat? She wears it.

In the end everything important is in. "The same Tara," says grandmother, "only smaller packed."

This chapter packs a neural network.
:::

## What a Jetson is

A **Jetson** is a complete computer on a board as small as a playing card or a hand: processor, GPU and memory together. Robots carry it because it needs little power, has connectors for cameras, and speaks the same CUDA language as the big cards.

| Module | Memory | Power | Good for |
|---|---|---|---|
| **Orin Nano Super** | 8 GB | 7–25 W | learning, small robots, cameras |
| **Orin NX** | 8 / 16 GB | 10–40 W | drones, small vehicles |
| **AGX Orin** | 32 / 64 GB | 15–60 W | several cameras, larger networks |
| **T4000 (Thor)** | 64 GB | about 40–70 W | humanoids, foundation models |
| **T5000 (Thor)** | 128 GB | 40–130 W | the largest models on board |

::: warn Two units that must not be compared
Orin is advertised in **TOPS** (whole numbers with 8 bits), Thor in **FP4 teraflops** (tiny decimal numbers with 4 bits, half of them allowed to be zero). It is like comparing kilometres with litres. Compare only *your own network, measured on both*.
:::

The software is called **JetPack**: Linux for Jetson, CUDA, TensorRT and tools. Three commands that every Jetson person knows:

```sh
sudo nvpmodel -q          # which power mode? (a "slow" Jetson is often only in the saving mode)
sudo jetson_clocks        # all clocks to maximum, for honest measuring
tegrastats                # memory, GPU load, temperature, every second
```

## Will it fit?

A network is a large bag of numbers. Its size is easy: **how many numbers × how many bytes each**.

```python
kinds = {"FP32": 4, "FP16": 2, "INT8 / FP8": 1, "FP4 / INT4": .5}
nets = {"small policy (1 million)": 1e6, "camera network (40 million)": 40e6, "robot model (3 billion)": 3e9, "language model (30 billion)": 30e9}
print(f"{'':30s}" + "".join(f"{k:>13s}" for k in kinds))
for name, n in nets.items():
    print(f"{name:30s}" + "".join(f"{n * b / 1e9:10.3f} GB" for b in kinds.values()))
free = 8 - 2.5                                                    # GB on a small board, minus system, cameras, ROS
print(f"on a board with 8 GB, about {free} GB are really free:", ", ".join(k for k, b in kinds.items() if 3e9 * b * 1.3 / 1e9 < free), "would fit for the robot model")
```
```out
                                       FP32         FP16   INT8 / FP8   FP4 / INT4
small policy (1 million)           0.004 GB     0.002 GB     0.001 GB     0.001 GB
camera network (40 million)        0.160 GB     0.080 GB     0.040 GB     0.020 GB
robot model (3 billion)           12.000 GB     6.000 GB     3.000 GB     1.500 GB
language model (30 billion)      120.000 GB    60.000 GB    30.000 GB    15.000 GB
on a board with 8 GB, about 5.5 GB are really free: INT8 / FP8, FP4 / INT4 would fit for the robot model
```

(The factor 1.3 is for the working memory while it thinks. It is a rule of thumb.)

## Smaller numbers: quantisation

A normal number in a network has 32 bits. That is like writing the price of bread as 2.4999998. **Quantisation** rounds: 2.50. With 8 bits you have only 256 possible values. So you choose a *step* and store "how many steps".

```formula
stored number = round( true number ÷ step )        step = largest value ÷ 127
```

The danger: **one giant decides the step for everybody.** If one number is 100 and all others lie around 1, the step is almost 1, and all the small ones become 0 or 1. Watch:

```python
import numpy as np
rng = np.random.default_rng(0)
X = rng.uniform(-1, 1, (4000, 6)); y = np.sin(3 * X[:, 0]) * X[:, 1] + X[:, 2]**2 - .5 * X[:, 3] * X[:, 4]
W1, b1 = rng.normal(0, 1.5, (6, 300)), rng.uniform(-2, 2, 300)
W1[:, 0] *= 40; b1[0] *= 40                                       # one giant, as it happens in real networks
relu = lambda z: np.maximum(0, z)
H = relu(X[:3000] @ W1 + b1); H[:, 0] /= 40
W2 = np.linalg.solve(H.T @ H + 1e-2 * np.eye(300), H.T @ y[:3000]); W2[0] /= 40
test, true = X[3000:], y[3000:]
def q(a, axis=None, bits=8):                                      # round to steps; axis=0: every column has its own step
    top = 2**(bits - 1) - 1; step = np.abs(a).max(axis=axis, keepdims=axis is not None) / top
    return np.round(a / step) * step
def run(W1, W2): return relu(test @ W1 + b1) @ W2
def error(p): return np.sqrt(np.mean((p - true)**2))
print(f"always saying the average          error {np.std(true):.3f}")
print(f"32 bits                            error {error(run(W1, W2)):.3f}")
print(f"8 bits, one step for the whole     error {error(run(q(W1), q(W2))):.3f}")
print(f"8 bits, one step for each column   error {error(run(q(W1, 0), q(W2))):.3f}")
print(f"4 bits, one step for each column   error {error(run(q(W1, 0, 4), q(W2))):.3f}")
```
```out
always saying the average          error 0.529
32 bits                            error 0.169
8 bits, one step for the whole     error 0.462
8 bits, one step for each column   error 0.202
4 bits, one step for each column   error 0.232
```

The same 8 bits: once nearly worthless, once close to the original. The art is not "8 bits". The art is **where the steps are**. Tools do this for you: they run some hundred real examples through the network and look at how large the numbers get. This is **calibration**. Give it examples from *your* robot, with darkness and backlight, not only pretty pictures.

If the loss is still too large, train a little with the rounding switched on (*quantisation-aware training*).

## From PyTorch to the robot

```flow
PyTorch model | flexible, slow to start
ONNX file | a neutral recipe that many programs can read
TensorRT engine | baked for exactly this chip
Robot program | C++ or Python calls it 30 times a second
```

**ONNX** is like a sheet of music: every orchestra can play it. **TensorRT** is the orchestra of the NVIDIA chip. It joins steps, chooses the quickest routine for each, and tries them out on your chip. The result, the *engine*, belongs to this chip and this version. On another chip you must bake again.

```py
import torch, onnxruntime as ort, numpy as np

model.eval()                                                      # forgetting this line is the classic mistake
example = torch.zeros(1, 48)
torch.onnx.export(model, (example,), "policy.onnx", input_names=["observation"], output_names=["action"], dynamo=True)

session = ort.InferenceSession("policy.onnx", providers=["TensorrtExecutionProvider", "CUDAExecutionProvider", "CPUExecutionProvider"])
for _ in range(1000):                                             # never trust an export: compare
    x = np.random.randn(1, 48).astype(np.float32)
    a = model(torch.from_numpy(x)).detach().numpy()
    b = session.run(None, {"observation": x})[0]
    assert np.abs(a - b).max() < 1e-4
```

With the command line tool of TensorRT you measure without writing a program:

```sh
trtexec --onnx=policy.onnx --fp16 --saveEngine=policy.engine
```

::: tip Three ways, from easy to fast
**ONNX Runtime** (easy, runs everywhere, can use TensorRT inside) → **Torch-TensorRT** (stay in PyTorch) → **TensorRT directly** (most work, most speed). Begin on the left. Go right only when your measurement says so.
:::

## The average is a liar

A control loop runs 50 times a second. So the network has 20 ms. Which computer is better?

```python
rng = np.random.default_rng(2)
n = 50 * 3600                                                     # one hour at 50 Hz
a = rng.normal(8, 1, n) + (rng.random(n) < .002) * rng.uniform(20, 60, n)     # quick, but sometimes hiccups
b = rng.normal(14, .8, n)                                          # slow and steady
for name, t in (("computer A", a), ("computer B", b)):
    print(f"{name}: average {t.mean():4.1f} ms, 99% below {np.percentile(t, 99):4.1f} ms, worst {t.max():4.0f} ms, too late {np.sum(t > 20):4d} times in one hour")
```
```out
computer A: average  8.1 ms, 99% below 10.4 ms, worst   71 ms, too late  357 times in one hour
computer B: average 14.0 ms, 99% below 15.9 ms, worst   18 ms, too late    0 times in one hour
```

A has the nicer average. B is the better robot. **For robots the worst case counts.** Hiccups come from: memory that is requested in the middle of the loop, a recording to a slow card, heat that lowers the clock, another program that wants the GPU, too.

The cures: reserve all memory at the start, warm up, use a queue of length one, give the control loop its own processor core, let the fast loop run *without* waiting for the slow network, and measure with the housing closed, after 30 minutes, in summer.

## What if it is still too slow?

| Ask first | Then |
|---|---|
| Is the network the slow part at all? | measure: often it is the picture decoding |
| Does it need the large picture? | half the width and height: a quarter of the work |
| Does it need each picture? | detect 5 times a second, *track* in between |
| Is there a smaller brother? | train the small one to imitate the large one: *distillation* |
| Must it be here? | thinking slowly may happen in a server; not falling over must happen on board |

::: key Words that experts use
- **Latency** is the time for *one* answer, **throughput** the number of answers per second. Many pictures at once raise the throughput *and* the latency. A robot needs low latency; a data centre loves throughput.
:::

::: nv
**Triton** serves many models on a server, and also inside Isaac ROS. **NIM** is a finished container with a model and a server. **DeepStream** and **Holoscan** are for streams of video and sensors. *Model Optimizer* is NVIDIA's open tool for quantising, thinning and distilling networks.
:::

::: warn Keep the receipt
Three months later nobody knows which file runs on the robot. Store next to every engine: name and checksum of the model, training data, version of JetPack and TensorRT, precision, measured error and time. And keep the **old** engine on the robot, so that you can go back within a minute.
:::

::: job
**"You get a PyTorch model that needs 90 ms on the Jetson. We need 30."** Say your steps aloud: measure each part and check the power mode. Export to ONNX, compare the outputs, run TensorRT with FP16 (often two to four times faster at almost no cost). Then smaller input, then INT8 with calibration, with the *task's* success as the measure and not only the network's error. Then a smaller model. After each step: one table with time, worst time and success.
:::

::: can
- I can calculate how much memory a network needs.
- I can explain why one giant number ruins the 8-bit version.
- I can name the four stations from PyTorch to the robot.
- I can explain why the average time is a liar.
:::

::: quiz
Q: A model has 2 billion numbers in FP16. How much memory is that?
A: 2 billion × 2 bytes = 4 GB, plus working memory.
Q: What is calibration in quantisation?
A: Running real examples through the network to see how large the numbers get, so that good step sizes can be chosen.
Q: May you copy a TensorRT engine from an Orin to a Thor?
A: No. It was built for one chip and one version. Take the ONNX file and build it again.
Q: The Jetson is suddenly half as fast as yesterday. What do you check first?
A: The power mode (nvpmodel) and the temperature (tegrastats).
:::
