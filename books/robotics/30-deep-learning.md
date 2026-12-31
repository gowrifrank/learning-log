# Deep learning: the bricks of modern AI
> Three kinds of bricks, one training loop. With them people build eyes, ears, language and movement.

::: story The orchestra of small helpers
A thousand small helpers sit in a tall house. On the ground floor, each one looks at a tiny piece of the picture and calls: "Here is an edge!" On the first floor somebody hears three edges: "A corner!" Higher: "An ear!" At the top: "A cat."

Nobody has seen the whole cat. And still, the house knows it.
:::

## Tensors: tables with more directions

A **tensor** is a table with any number of directions. Learn to read *shapes*; it solves half of all errors.

| Shape | What it could be |
|---|---|
| (7,) | seven joint angles |
| (4096, 7) | the same for 4,096 robots |
| (32, 3, 224, 224) | 32 pictures, 3 colours, 224 × 224 |
| (32, 50, 512) | 32 sentences of 50 words, each word 512 numbers |

## PyTorch in one page

```py
import torch
from torch import nn

device = "cuda" if torch.cuda.is_available() else "cpu"
net = nn.Sequential(nn.Linear(12, 256), nn.ELU(), nn.Linear(256, 128), nn.ELU(), nn.Linear(128, 7)).to(device)
opt = torch.optim.AdamW(net.parameters(), lr=3e-4)

for x, y in loader:                                   # x: (batch, 12), y: (batch, 7)
    x, y = x.to(device), y.to(device)
    loss = nn.functional.mse_loss(net(x), y)          # guess, measure
    opt.zero_grad()                                   # forget the old slopes
    loss.backward()                                   # new slopes for each knob
    torch.nn.utils.clip_grad_norm_(net.parameters(), 1.0)
    opt.step()                                        # turn the knobs

net.eval()                                            # exam mode
with torch.no_grad():
    action = net(state)
torch.save(net.state_dict(), "policy.pt")
```

Say the five lines in the middle until you can write them in your sleep: *guess, loss, zero, backward, step.*

::: warn The classics
Forgot `zero_grad`: slopes pile up. Forgot `eval()`: dropout and batch norm still behave as in training. Tensor on the CPU, net on the GPU: error. Shapes (32,) and (32, 1) in a loss: **no error, but nonsense**, because broadcasting makes a 32 × 32 table.
:::

```python
import numpy as np
a, b = np.zeros(32), np.zeros((32, 1))
print("difference of (32,) and (32, 1) has shape", (a - b).shape)
```
```out
difference of (32,) and (32, 1) has shape (32, 32)
```

## Brick 1: the fully connected net (MLP)

Everything connected with everything. Best when the input is a short list of numbers: joint angles, speeds, distances. Most walking policies are an MLP with only 3 layers. Small, and it runs in microseconds.

## Brick 2: the convolution (CNN)

For pictures (chapter 23): the same small window slides over the picture. Two gifts: far fewer weights, and a cat is a cat on the left as well as on the right.

```python
h = w = 224
dense = h * w * 3 * 64
conv = 3 * 3 * 3 * 64 + 64
print(f"picture to 64 numbers, fully connected: {dense:,} weights")
print(f"picture to 64 feature maps, 3 x 3 conv : {conv:,} weights")
```
```out
picture to 64 numbers, fully connected: 9,633,792 weights
picture to 64 feature maps, 3 x 3 conv : 1,792 weights
```

**ResNet** (2015) added a detour around each block: `output = x + block(x)`. The block only has to learn the *change*. With this little plus sign, networks with hundreds of layers can be trained. The plus sign lives in nearly all networks today.

## Brick 3: attention (the transformer)

::: story The class discussion
*"The cup is on the table, because **it** is hot."* What is hot? You look back over the sentence and give attention to "cup", not to "table".

In a transformer, each word asks a question to all others: "Who is important for me?" Everybody answers with a number. Then each word takes a mixture of all, with the important ones counting more.
:::

Each token (word piece, picture piece, joint angle) makes three small lists:

- **Query**: what am I looking for?
- **Key**: what do I offer?
- **Value**: what do I tell you, if you listen to me?

```formula
attention = softmax( Q·Kᵀ / √d ) · V
```

*Compare each question with each offer, turn the scores into shares that add up to 1, and mix the messages.*

```python
def softmax(x):
    e = np.exp(x - x.max(-1, keepdims=True)); return e / e.sum(-1, keepdims=True)
def attention(Q, K, V):
    share = softmax(Q @ K.T / np.sqrt(K.shape[-1]))
    return share @ V, share

words = ["cup", "table", "it", "hot"]
K = np.array([[4., 0], [0, 4], [1, 1], [2, 0]])       # what each word offers: [can be hot, is furniture]
V = K.copy()
q_it = np.array([[3., 0]])                             # "it" searches for something that can be hot
_, share = attention(q_it, K, V)
for w_, s in zip(words, share[0]): print(f"it -> {w_:5s} {100 * s:5.1f}%")
```
```out
it -> cup    98.4%
it -> table   0.0%
it -> it      0.2%
it -> hot     1.4%
```

Why did this conquer the world? It connects things far apart, it works for **everything** that can be cut into tokens (text, pictures, sounds, actions), and it gets better and better with more data. Costs: with n tokens there are n × n comparisons, so long inputs are expensive.

- **Self-attention**: tokens of one input look at each other.
- **Cross-attention**: action tokens look at picture tokens. "Hand, look at the cup!"
- **Causal mask**: while writing, a word may only look back.
- **ViT**: cut a picture into 16 × 16 pieces and treat them as words.
- **Positional encoding**: without it, "dog bites man" and "man bites dog" are the same.

## Fine-tuning: standing on a giant

Hardly anybody trains from zero. Take a network that has seen millions of pictures, and train it a little further with your 500 examples. **LoRA** trains only small additional tables and leaves the giant frozen: less memory, quicker, and you can swap them.

## Numbers and their price

Weights are stored as numbers with 32, 16, 8 or 4 bits. A model with 3 billion weights:

```python
for bits in (32, 16, 8, 4):
    print(f"{bits:>2} bits: {3e9 * bits / 8 / 1e9:5.1f} GB")
```
```out
32 bits:  12.0 GB
16 bits:   6.0 GB
 8 bits:   3.0 GB
 4 bits:   1.5 GB
```

Training needs several times more (slopes, optimiser, intermediate results). This little calculation tells you which graphics card you need, before you buy one.

::: key
MLP for lists, CNN for pictures, transformer for everything that can be cut into pieces. The training loop is always the same.
:::

::: nv
PyTorch runs on NVIDIA cards through **CUDA** and **cuDNN**. *Mixed precision* (16-bit numbers in most places) makes training two to three times faster with one line. For running on a robot, the net is exported to **ONNX** and made fast with **TensorRT** (chapter 46).
:::

::: job
**"Explain attention to a colleague."** Start with the class discussion, then Q, K, V, then the formula, then the price n². Common follow-ups: why divide by √d? (Otherwise the scores get large, softmax becomes nearly 0 or 1, and the slopes vanish.) Why several heads? (Each can look for another kind of relation.)
:::

::: can
- I can read shapes and guess what they mean.
- I can write the PyTorch loop from memory.
- I can choose between MLP, CNN and transformer.
- I can calculate the memory of a model.
:::

::: quiz
Q: What do the five lines of the training loop do?
A: Guess, calculate the loss, set old slopes to zero, calculate new slopes, turn the weights.
Q: Why does a CNN need fewer weights than an MLP for pictures?
A: The same small window is used at every place.
Q: What is a residual connection?
A: The input is added to the output of the block, so the block learns only the change and the slopes flow better.
Q: You double the number of tokens. What happens to the attention cost?
A: About four times larger.
Q: How much memory do the weights of a 7-billion model need in 16 bits?
A: 14 GB.
:::
