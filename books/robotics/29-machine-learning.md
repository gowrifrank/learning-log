# Machine learning from zero
> Do not write the rule. Show examples, and let the computer find the rule.

::: story How Tara learned "dog"
Nobody ever gave Tara a list: *four legs, fur, a wet nose, barks.* She saw a dog, and somebody said "dog!" She saw a cat and said "dog!", and somebody said "no, cat". After a few hundred such moments she was never wrong again.

She cannot write down the rule. But she has it.

**Machine learning** is this: examples, a guess, a correction, again.
:::

## Two ways to make a program

| Classic | Learning |
|---|---|
| a human writes the rule | a human collects examples |
| rule + input → answer | examples → **rule** |
| good for: taxes, motor control | good for: pictures, speech, movement |
| you can read why | you must test why |

## The smallest learning machine

One input x, one output y. We believe that y = w·x + b. Two knobs, w and b. Which position is best? Look at the mistakes and turn the knobs downhill (chapter 9).

```python
import numpy as np
rng = np.random.default_rng(0)
x = rng.uniform(0, 5, 100)                       # weight on Bolt's arm in newtons
y = 0.8 * x + 0.5 + rng.normal(0, 0.1, 100)      # how far the spring bends, in cm (the secret rule)
w = b = 0.0
for step in range(501):
    guess = w * x + b
    wrong = guess - y
    loss = np.mean(wrong ** 2)
    if step in (0, 10, 100, 500): print(f"step {step:>3}: loss {loss:.4f}  w {w:.2f}  b {b:.2f}")
    w -= 0.05 * np.mean(2 * wrong * x)            # the slope for w
    b -= 0.05 * np.mean(2 * wrong)                # the slope for b
```
```out
step   0: loss 8.6803  w 0.00  b 0.00
step  10: loss 0.0189  w 0.85  b 0.30
step 100: loss 0.0096  w 0.81  b 0.47
step 500: loss 0.0094  w 0.80  b 0.50
```

It found 0.8 and 0.5 without being told. Every word you need is here:

- **Model**: the formula with knobs.
- **Parameters** (weights): the knobs. Large models have billions.
- **Loss**: one number that says how wrong we are.
- **Learning rate**: how far we turn in each step (0.05).
- **Training**: the loop *guess, measure, turn*.

## A neuron, and why one is not enough

A **neuron**: multiply each input with a weight, add everything, then bend the result with a simple curve. The bend (**activation**) is essential. Without it, a thousand layers are only one straight line.

```formula
output = bend( w1·x1 + w2·x2 + … + b )
```

Put many neurons next to each other: a **layer**. Put layers behind each other: a **deep** network. Let us build one with nothing but NumPy, and give it a job from chapter 12: learn the inverse kinematics of a two-stick arm from examples.

```python
L1, L2 = 0.30, 0.25
def fk(t): return np.stack([L1*np.cos(t[:,0]) + L2*np.cos(t[:,0]+t[:,1]), L1*np.sin(t[:,0]) + L2*np.sin(t[:,0]+t[:,1])], 1)
def examples(n):
    t = np.stack([rng.uniform(0, 1.5, n), rng.uniform(0.3, 2.2, n)], 1)      # angles
    return (fk(t) - 0.2) * 5, t                                              # hand position -> angles

class Net:
    def __init__(self, sizes):
        self.W = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
        self.B = [np.zeros(b) for b in sizes[1:]]
    def forward(self, x):
        self.h = [x]
        for i, (W, B) in enumerate(zip(self.W, self.B)):
            x = x @ W + B
            if i < len(self.W) - 1: x = np.maximum(x, 0)                     # the bend: "ReLU"
            self.h.append(x)
        return x
    def backward(self, d):                                                    # the chain rule, from back to front
        gW, gB = [], []
        for i in reversed(range(len(self.W))):
            gW.insert(0, self.h[i].T @ d); gB.insert(0, d.sum(0))
            d = (d @ self.W[i].T) * (self.h[i] > 0)
        return gW, gB

net = Net([2, 64, 64, 2])
P = net.W + net.B; m = [0 * p for p in P]; v = [0 * p for p in P]
for step in range(1, 4001):
    X, T = examples(256)
    d = 2 * (net.forward(X) - T) / len(X)
    gW, gB = net.backward(d)
    rate = 3e-3 * (1 - step / 4001)
    for p, g, a, b2 in zip(P, gW + gB, m, v):                                 # Adam: a clever step size for each knob
        a[:] = .9 * a + .1 * g; b2[:] = .999 * b2 + .001 * g * g
        p -= rate * (a / (1 - .9**step)) / (np.sqrt(b2 / (1 - .999**step)) + 1e-8)
X, T = examples(2000)
miss = np.linalg.norm(fk(net.forward(X)) - (X / 5 + 0.2), axis=1)
print(f"knobs: {sum(p.size for p in P)}, typical miss of the hand: {1000 * np.median(miss):.1f} mm")
```
```out
knobs: 4482, typical miss of the hand: 2.4 mm
```

You have just written a neural network with training, by hand, in 30 lines. What PyTorch does is this, for the graphics card, and it finds the slopes by itself.

::: key
**Guess → loss → slopes → turn the knobs. Repeat a million times.** ChatGPT, a humanoid that dances, and this toy are trained by the same loop.
:::

## The greatest danger: learning by heart

A pupil learns the answers of last year's exam. 100 points! In the new exam: 20 points. He learned the *answers*, not the *subject*. This is **overfitting**.

```python
x = np.sort(rng.uniform(0, 1, 12)); y = np.sin(5 * x) + rng.normal(0, .15, 12)
xt = np.linspace(0.02, 0.98, 200);  yt = np.sin(5 * xt)
print("knobs | error on known examples | error on new ones")
for degree in (1, 3, 11):
    c = np.polynomial.Polynomial.fit(x, y, degree)
    print(f"{degree + 1:>5} | {np.sqrt(np.mean((c(x) - y)**2)):23.3f} | {np.sqrt(np.mean((c(xt) - yt)**2)):.3f}")
```
```out
knobs | error on known examples | error on new ones
    2 |                   0.283 | 0.504
    4 |                   0.176 | 0.363
   12 |                   0.000 | 490.260
```

With 12 knobs for 12 points, the known examples are perfect and the new ones terrible. So we always split:

- **Training set** (about 80%): the exercise book.
- **Validation set** (10%): the practice exam. You use it to choose settings.
- **Test set** (10%): the final exam. **Open it once.** Whoever looks at it again and again learns it by heart as well, without noticing.

Medicine against overfitting: more data (the best), made-up variations (*augmentation*), a smaller model, stopping earlier, weight decay, dropout.

## Three families of learning

| Family | Teacher | Robot example |
|---|---|---|
| **Supervised** | the right answer for each example | picture → "cup"; demonstration → movement |
| **Self-supervised** | the data itself: hide a part, guess it | next word, next picture of a video |
| **Reinforcement** | only a reward: warm, cold | learning to walk |

::: warn Garbage in, garbage out
If all training pictures of cups were made in the morning, the network learned "morning light = cup". A model knows only what its data shows. Look at 100 random examples **with your own eyes** before you train anything. It is the most profitable hour in machine learning.
:::

::: key Words that experts use
- **Epoch:** once through all examples. **Batch:** the handful of examples for one step. With 1,000 examples and batches of 50, one epoch has 20 steps.
:::

::: nv
Training is done with thousands of small multiplications at the same time, and this is what graphics cards are made for. Chapter 37 shows why. For robots, **Isaac Sim** produces the examples: it can make thousands of labelled pictures or movements per hour, and nobody has to draw a box by hand.
:::

::: job
**"Training loss goes down, validation loss goes up. What happens, what do you do?"** Overfitting. Say what you would check in order: is there a leak or a shift between the sets? More or more varied data, augmentation, regularisation, smaller model, early stopping. And if **both** stay high: underfitting; the model is too small, the learning rate wrong, or there is a bug. A favourite trick: first try to overfit **ten** examples on purpose. If this fails, the code has a bug.
:::

::: can
- I can explain learning with Tara and the dog.
- I can name model, parameters, loss, learning rate.
- I can explain why a network needs bends.
- I can explain overfitting and the three data sets.
:::

::: quiz
Q: What happens when the learning rate is much too large?
A: The steps jump over the valley, the loss grows or becomes NaN.
Q: Why does a deep network without activation functions make no sense?
A: Several linear layers together are still only one linear layer.
Q: How often may you use the test set?
A: Once, at the end. Everything else is done with the validation set.
Q: What does backpropagation calculate?
A: The slope of the loss for each weight, by the chain rule, from the last layer to the first.
Q: What is the quickest check whether your training code is right?
A: Try to learn ten examples perfectly. A healthy network can do that.
:::
