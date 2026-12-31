# Cameras: how a picture is made
> A camera turns a big 3D world into a small flat table of numbers. To get back, you must know how.

::: story The dark box
Grandfather takes a shoebox (not Bolt!), makes a tiny hole in one side and puts thin paper on the other. In the dark room, with a candle in front, Tara sees a small candle on the paper. **Upside down!**

"Light goes straight," he says. "The top of the candle can only reach the bottom of the paper." This is the **pinhole camera**. The camera in a robot worth a million follows the same rule.
:::

## The pinhole rule

A thing twice as far away looks half as big. That is all:

```formula
u = fx · X / Z + cx        v = fy · Y / Z + cy
```

- **X, Y, Z**: the point, seen from the camera. Z looks forward, X to the right, Y **down**.
- **u, v**: the pixel. u to the right, v down.
- **fx, fy**: the focal length in pixels: how strongly the lens zooms.
- **cx, cy**: the middle of the picture.

These four numbers are the **intrinsics**. Where the camera sits is the **extrinsics**, a transform like in chapter 8.

```python
import numpy as np
fx = fy = 600.0; cx, cy = 320.0, 240.0
def project(p): return np.array([fx * p[0] / p[2] + cx, fy * p[1] / p[2] + cy])
for z in (0.5, 1.0, 2.0):
    a, b = project([-.025, 0, z]), project([.025, 0, z])
    print(f"a 5 cm ball at {z} m is {b[0] - a[0]:.0f} pixels wide")
print("half a pixel of error at 1 m =", round(1000 * 0.5 / fx, 2), "mm")
```
```out
a 5 cm ball at 0.5 m is 60 pixels wide
a 5 cm ball at 1.0 m is 30 pixels wide
a 5 cm ball at 2.0 m is 15 pixels wide
half a pixel of error at 1 m = 0.83 mm
```

## Going back: the lost number

From a pixel you cannot know the distance. A small near thing and a big far thing look the same. A pixel gives only a **ray**. To get the point, you need one more fact:

- a **depth** camera tells you Z, or
- you know that the thing lies **on the table** (a plane), or
- you know its **size**, or
- you have a **second eye**.

```python
def back(u, v, z): return np.array([(u - cx) * z / fx, (v - cy) * z / fy, z])
p = np.array([0.12, -0.05, 0.80])
u, v = project(p)
print("pixel:", np.round([u, v], 1), "-> with depth 0.80:", np.round(back(u, v, .80), 3))
print("same pixel, wrong depth 0.90:", np.round(back(u, v, .90), 3))

# no depth, but we know: it lies on the table
def on_table(u, v, R, cam, height=0.0):
    ray = R @ np.array([(u - cx) / fx, (v - cy) / fy, 1.0])      # direction in the room
    s = (height - cam[2]) / ray[2]
    return cam + s * ray
R_down = np.array([[1, 0, 0], [0, -1, 0], [0, 0, -1.0]])         # a camera that looks straight down
print("on the table:", np.round(on_table(380, 200, R_down, np.array([.5, 0, 1.0])), 3))
```
```out
pixel: [410.  202.5] -> with depth 0.80: [ 0.12 -0.05  0.8 ]
same pixel, wrong depth 0.90: [ 0.135 -0.056  0.9  ]
on the table: [0.6   0.067 0.   ]
```

## Two eyes: stereo

Close your left eye, then your right eye. Your finger jumps, the mountain does not. The jump in pixels is the **disparity** d. With the distance between the eyes B (baseline):

```formula
Z = f · B / d
```

```python
B = 0.06
for z in (0.5, 1, 2, 4):
    d = fx * B / z
    wrong = fx * B / (d - 0.25) - z
    print(f"{z:>3} m: the jump is {d:5.1f} pixels; a quarter pixel of error = {100 * wrong:5.1f} cm")
```
```out
0.5 m: the jump is  72.0 pixels; a quarter pixel of error =   0.2 cm
  1 m: the jump is  36.0 pixels; a quarter pixel of error =   0.7 cm
  2 m: the jump is  18.0 pixels; a quarter pixel of error =   2.8 cm
  4 m: the jump is   9.0 pixels; a quarter pixel of error =  11.4 cm
```

The error grows with the **square** of the distance. Stereo is great for near things and poor for far things. This one formula decides which camera you buy.

## Lenses bend the world: calibration

Real lenses make straight lines curved, most at the edges. To repair the picture, we must know the lens. So we photograph a **chessboard** many times: the program knows that the corners are, say, exactly 25 mm apart, and searches for the numbers (intrinsics and distortion) that make all pictures fit.

```sh
# OpenCV can do it all: find the corners, then solve
python calibrate.py --board 9x6 --square 0.025 images/*.png
# good result:  reprojection error below 0.3 pixels
```

**Reprojection error** is the honest judge: take the known corners, project them with the found numbers, and see how many pixels they are away from the real ones.

::: warn Five sins of calibration
1. All pictures from the same distance and angle.
2. The board never reaches the corners of the picture.
3. The paper is not flat.
4. Autofocus is on, so the lens changes later.
5. The camera was bumped after calibration. (Check it each morning with one picture.)
:::

## Light, time and motion

- **Exposure**: how long the eye is open. Long: bright but blurred. Short: sharp but dark.
- **Rolling shutter**: cheap cameras read line by line. A quick robot sees leaning buildings. **Global shutter** takes all lines at once. Take it for anything that moves.
- **Latency**: from light to number passes time, often 30 to 100 ms. Know it, and use the time stamp.

::: key
A camera is a **measuring instrument**, not only an eye. Focal length, position, time: when these three are known, a pixel becomes a place in the world.
:::

::: key Words that experts use
- **AprilTag:** a square black-and-white sign whose corners the camera finds exactly. As the size is known, one picture gives place and direction. Ideal for calibration and for charging stations.
- **Depth camera:** measures a distance for each pixel, with two eyes, a projected pattern or the time of flight of light.
- **Visual servoing:** the hand is steered directly by what the camera sees ("the hole is still 12 pixels to the left"), until the picture is right. It forgives a bad calibration.
:::

::: nv
In Isaac Sim you set focal length, aperture, lens distortion, noise and depth settings of each camera, so that the simulated picture equals the real one. Then you get what no real camera gives: the exact mask, depth and pose of each object, for free. That is the root of **synthetic data** (chapter 41).
:::

::: job
**"Your robot reaches 8 mm to the left of each object. How do you find out why?"** Split the chain: (1) does the detector mark the right pixel? draw it; (2) intrinsics: is the error larger at the picture's edge? (3) hand-eye: does the error turn when the camera turns? (4) arm: send the hand to a known point without a camera. A constant error is a transform; an error that changes with the place is a lens or a model.
:::

::: try Your thumb as a ruler, 10 minutes
Stretch out your arm, and cover something of known size with your thumb. Measure your thumb and your arm. Use *size / distance = thumb / arm* to calculate how far away the thing is. This is the pinhole rule.
:::

::: can
- I can explain why things twice as far look half as big.
- I can go from a pixel with depth back to a point.
- I can explain stereo, and why it is weak at a distance.
- I can say what calibration finds and how to judge it.
:::

::: quiz
Q: What are intrinsics and extrinsics?
A: Intrinsics describe the lens and picture (fx, fy, cx, cy, distortion). Extrinsics say where the camera is and how it is turned.
Q: How many pixels wide is a 10 cm box at 2 m with f = 600?
A: 600 × 0.1 / 2 = 30 pixels.
Q: Your stereo camera has a 1 cm error at 1 m. What do you expect at 3 m?
A: About 9 cm, because it grows with the square.
Q: Why does a robot in motion need a global shutter?
A: With a rolling shutter, the lines are taken at different times and the picture is bent.
Q: What is a good reprojection error?
A: Clearly under one pixel, usually below about 0.3 to 0.5.
:::
