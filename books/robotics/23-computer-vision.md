# Computer vision: from pixels to things
> Millions of numbers go in. "Red cup, here, turned like this" comes out.

::: story What did you see first?
Tara shows grandfather a photo for one second and hides it. "What was in it?" "A dog, on a blue chair, looking left."

He did not say: *"In line 200 there were 34 brown dots."* His brain made **things** out of dots, in a fifth of a second. Computers needed fifty years to learn it. Since 2012 they can.
:::

## A picture is a table

Height × width × 3 colours, each from 0 to 255. So all our NumPy tricks work on pictures.

```python
import numpy as np
rng = np.random.default_rng(0)
img = rng.integers(60, 90, (48, 64, 3)).astype(np.uint8)         # a grey road with some noise
img[12:22, 40:50] = (220, 60, 40)                                # a red traffic sign
img[30:40, 10:20] = (60, 170, 70)                                # a green bush

r, g, b = [img[..., i].astype(int) for i in range(3)]
red = (r > 150) & (g < 110)
rows, cols = np.nonzero(red)
print("shape:", img.shape, " red pixels:", red.sum())
print(f"middle of the red thing: column {cols.mean():.1f}, row {rows.mean():.1f}")
```
```out
shape: (48, 64, 3)  red pixels: 100
middle of the red thing: column 44.5, row 16.5
```

Colour + middle point + chapter 22 = the place of the sign. For a clean scene with known colours, this simple method is **fast, exact and explainable**. Do not laugh at it; a lot of factories run like this. It breaks when the sun moves.

::: tip Brightness fools you, colour less
Change RGB to **HSV** (hue, saturation, value). The *hue* of a red sign stays nearly the same in light and shadow.
:::

## Convolution: a small window that looks for a pattern

Take a tiny 3 × 3 table, the **kernel**. Slide it over the picture. At each place multiply and add. The result is big where the picture looks like the kernel.

```python
def slide(im, k):
    h, w = im.shape; out = np.zeros((h - 2, w - 2))
    for y in range(h - 2):
        for x in range(w - 2):
            out[y, x] = (im[y:y+3, x:x+3] * k).sum()
    return out
edge = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])            # looks for "dark left, bright right"
e = slide(r.astype(float), edge)
y, x = np.unravel_index(np.argmax(e), e.shape)
print("strongest left edge near column", x + 1, " strongest right edge near column", np.unravel_index(np.argmin(e), e.shape)[1] + 1)
```
```out
strongest left edge near column 40  strongest right edge near column 50
```

A **convolutional network** (chapter 30) is exactly this, with one change: nobody chooses the kernels. The network **learns** them from examples: first edges, then corners, then eyes, then dogs.

## The questions we can ask a picture

| Question | Name | Answer |
|---|---|---|
| What is in it? | classification | "cup" |
| Where are the things? | detection | boxes with names |
| Which pixels belong to it? | segmentation | a mask |
| How is it turned in space? | 6D pose estimation | a transform |
| How far is each pixel? | depth estimation | a depth picture |
| Where do the pixels move? | optical flow | arrows |
| What does it mean? | vision-language model | a sentence |

## How to judge a detector

Two boxes: mine and the true one. **IoU** (intersection over union) = common area ÷ total area. 1 is perfect. Over 0.5 often counts as "found".

```python
def iou(a, b):                                                    # boxes: x1, y1, x2, y2
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1])
    both = max(0, w) * max(0, h)
    area = lambda q: (q[2] - q[0]) * (q[3] - q[1])
    return both / (area(a) + area(b) - both)
print("a little off:", round(iou((10, 10, 50, 50), (15, 12, 55, 52)), 2), " far off:", iou((0, 0, 10, 10), (20, 20, 30, 30)))

found_right, found_wrong, missed = 90, 10, 30
precision, recall = found_right / (found_right + found_wrong), found_right / (found_right + missed)
print(f"precision {precision:.2f}: when it says 'cup', it is right this often")
print(f"recall    {recall:.2f}: this many of the real cups were found")
```
```out
a little off: 0.71  far off: 0.0
precision 0.90: when it says 'cup', it is right this often
recall    0.75: this many of the real cups were found
```

Precision or recall, which counts more? **It depends on what a mistake costs.** For a person detector on a robot, a missed person is a catastrophe: take high recall and accept some false alarms. For picking fruit, a missed apple is only a pity.

## Models that nobody trained for your object

Until about 2021 you had to collect thousands of pictures of *your* objects. Then came **foundation models** for vision:

- **CLIP / SigLIP**: pictures and sentences in the same space. "Which picture fits *a dented can*?"
- **SAM** (Segment Anything): click on a thing, get its mask, though it has never seen it.
- **Grounding DINO**: write "the blue screwdriver", get a box.
- **DINO** features: general "what does this place look like" numbers for each patch.
- **FoundationPose**: pose of a new object from its 3D model.
- **FoundationStereo**: depth from two pictures without special training.

A modern robot often joins them: sentence → box → mask → pose → grasp.

```flow
"the blue screwdriver" | the wish
Box | Grounding DINO
Mask | SAM 2, which also follows it from picture to picture
Pose | FoundationPose with depth
Grasp | choose, transform, move
```

::: key Words that experts use
- **6-DoF pose** (or 6D pose): where a thing is and how it is turned, three plus three numbers. A frame in the picture says *what*, only the pose says *how to grasp*.
:::

::: nv
All of these run as ready packages in **Isaac ROS**, made fast with **TensorRT** (chapter 46). When a standard model is not good enough, make pictures of your object in **Isaac Sim Replicator** with random light, colours and places, train on them, and add a few hundred real pictures. Often that beats weeks of hand labelling.
:::

::: warn Three ways vision fools its engineer
1. **Leaking**: pictures from the same video in training and in test. The result looks wonderful and is worthless.
2. **The rare case**: 99% correct, but the missing 1% are all *transparent* bottles.
3. **The changed world**: a new lamp, a new floor, and the network is lost. Log pictures of failures from day one.
:::

::: job
**"Detector or end-to-end policy?"** A detector in the middle can be tested, explained and exchanged; it fails where a pose is not the right word (cloth, liquids). End to end learns what matters by itself, but needs much data and is hard to debug. A mature answer: start with the pipeline, measure, and replace the weakest part by learning.
:::

::: can
- I can find a coloured thing with NumPy.
- I can explain a convolution as a sliding window.
- I can explain IoU, precision and recall with an example.
- I can build a chain from a sentence to a grasp.
:::

::: quiz
Q: Why is hue better than RGB for a red sign?
A: It hardly changes when the light gets brighter or darker.
Q: A person detector: precision or recall first?
A: Recall. Missing a person is far worse than a false alarm.
Q: Two boxes of 10 × 10 overlap in 5 × 10. IoU?
A: 50 / (100 + 100 − 50) = 0.33.
Q: What does segmentation give that detection does not?
A: The exact pixels of the thing, not only a box.
Q: Your model has 99% on the test set and fails in the hall. First suspicion?
A: The test set is too similar to the training set (leak), or the hall looks different from both.
:::
