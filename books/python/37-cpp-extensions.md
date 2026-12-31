# Python with a turbo: C++, Numba, Cython, Warp
> Python is the driver. Now and then he needs a bigger engine.

::: story The express kitchen
At Diwali the station is full. Uncle Raju takes orders, jokes with the guests, knows who gets sugar. But rolling 2,000 samosas? He passes that on to the big kitchen behind the wall, with **one** slip of paper: "2,000 pieces, potato." An hour later they come back in **one** box.

He doesn't send 2,000 slips. The way to the kitchen costs time as well.
:::

That's the whole secret of fast Python: **few trips, much work per trip.** NumPy does it, PyTorch does it, and in this chapter you build your own kitchen.

## Do I need it at all?

| Ask in this order | If yes |
|---|---|
| Is there a better idea (chapter 33, step 2)? | take it, it wins every time |
| Is there a library that can do it already? | NumPy, SciPy, Polars … |
| Is it a loop over numbers? | **Numba**, one line |
| Is there existing C++ code, or a camera or motor driver? | **nanobind** or **pybind11** |
| Is it the same step for millions of points? | the graphics card: **Warp**, CuPy, PyTorch |

Our test: count the primes below 400,000 with the simplest method.

```python
def count_primes(start, stop):
    count = 0
    for n in range(start, stop):
        if n < 2: continue
        i, prime = 2, True
        while i * i <= n:
            if n % i == 0:
                prime = False
                break
            i += 1
        count += prime
    return count

print(count_primes(0, 100), count_primes(0, 10_000))
```
```out
25 1229
```

## The one-line turbo: Numba

```py
from numba import njit

@njit
def count_primes(start, stop):
    ...                       # exactly the same lines as above
```

At the first call Numba looks at the types, translates the function into machine code and keeps it. The first call therefore takes a moment. From the second on:

```bars
Python | 760 | 760 ms
C++ with nanobind | 38 | 38 ms
Numba | 23 | 23 ms
```

Measured on one PC, the same 33,860 primes each time. That Numba even beat our C++ here says little: with such small loops the order changes from compiler to compiler. The jump from 760 to under 40 is what counts. Numba can do numbers and arrays, but not your own classes, and no Pandas.

## The real thing: C++ with nanobind

You need a C++ compiler and three small files. The function itself has no idea of Python:

```cpp
#include <nanobind/nanobind.h>
namespace nb = nanobind;

int count_primes(int from, int to) {
    int count = 0;
    for (int n = from; n < to; ++n) {
        if (n < 2) continue;
        bool prime = true;
        for (long long i = 2; i * i <= n; ++i)
            if (n % i == 0) { prime = false; break; }
        count += prime;
    }
    return count;
}

NB_MODULE(fastprime, m) {
    m.def("count_primes", &count_primes, nb::arg("start"), nb::arg("stop"),
          "Count the prime numbers in [start, stop)");
}
```

The last block is the serving hatch between kitchen and stall: "In the module `fastprime` there is a function `count_primes` with two arguments."

`CMakeLists.txt` says how to build it:

```sh
cmake_minimum_required(VERSION 3.18)
project(fastprime LANGUAGES CXX)
find_package(Python 3.9 COMPONENTS Interpreter Development.Module REQUIRED)
execute_process(COMMAND "${Python_EXECUTABLE}" -m nanobind --cmake_dir
                OUTPUT_STRIP_TRAILING_WHITESPACE OUTPUT_VARIABLE nanobind_ROOT)
find_package(nanobind CONFIG REQUIRED)
nanobind_add_module(fastprime fastprime.cpp)
install(TARGETS fastprime LIBRARY DESTINATION .)
```

And `pyproject.toml` which tools do it:

```sh
[build-system]
requires = ["scikit-build-core", "nanobind"]
build-backend = "scikit_build_core.build"

[project]
name = "fastprime"
version = "0.1.0"
requires-python = ">=3.12"
```

```sh
uv pip install .
python -c "import fastprime; print(fastprime.count_primes(0, 400_000))"
```
```out
33860
```

::: nv You meet this everywhere in robotics
The large robot and simulation programs are built just like this: a fast core in C++ (or on the graphics card), with a Python surface on top. When you call `sim.step()` in Python, you pass one slip of paper through the hatch.
:::

### pybind11 or nanobind?

Same author, almost the same spelling. **pybind11** is older, can do more special things, and you find it in many existing projects. **nanobind** is newer and slimmer: it compiles faster and makes smaller files. For something new: nanobind. For an existing project: whatever is there.

### Arrays without copying

```cpp
#include <nanobind/ndarray.h>

void add_one(nb::ndarray<float, nb::ndim<1>, nb::c_contig, nb::device::cpu> a) {
    float *p = a.data();
    for (size_t i = 0; i < a.shape(0); ++i) p[i] += 1.0f;
}
```

C++ gets the **address** of the NumPy array and works in the same memory. No copy. That matters with camera pictures: 30 pictures a second at 6 MB each would be 180 MB a second, only for copying.

::: warn Three dangers behind the hatch
- **No safety net.** In Python `a[99]` gives a friendly IndexError. In C++ it reads any memory, and maybe the program dies with *Segmentation fault*.
- **Who throws it away?** If C++ keeps an address while Python has already deleted the array, you read rubbish.
- **The GIL.** Long C++ work should let the other Python threads run: `nb::call_guard<nb::gil_scoped_release>()`. But then it must not touch any Python object.
:::

## Without a compiler: ctypes

`ctypes` belongs to Python and can call functions of a finished C library:

```python
import ctypes, ctypes.util
c = ctypes.CDLL(ctypes.util.find_library("m") or "libm.so.6")
c.sqrt.restype = ctypes.c_double          # you must say the types yourself
c.sqrt.argtypes = [ctypes.c_double]
print(c.sqrt(2.0))
```
```out
1.4142135623730951
```

Handy for small things. If you forget to say `restype`, C's answer is read as a whole number, and you get nonsense without an error.

## The graphics card in Python spelling: Warp

NVIDIA Warp translates a Python function for the graphics card. The function (the **kernel**) describes the work of *one* point, and the card does it for all at once:

```py
import warp as wp

@wp.kernel
def fall(x: wp.array(dtype=wp.vec3), v: wp.array(dtype=wp.vec3), dt: float):
    i = wp.tid()                               # which point am I?
    v[i] = v[i] + wp.vec3(0.0, 0.0, -9.81) * dt
    x[i] = x[i] + v[i] * dt

n = 1_000_000
x = wp.zeros(n, dtype=wp.vec3)
v = wp.zeros(n, dtype=wp.vec3)
wp.launch(fall, dim=n, inputs=[x, v, 0.01])    # one slip of paper, a million points
```

It also runs without a graphics card, on the normal processor. And Warp can calculate *backwards* through your kernel (chapter 35, `backward`), so that a robot can learn through a simulation.

| Tool | You write | Good for |
|---|---|---|
| Numba | Python with `@njit` | number loops on the processor |
| Cython | Python with types, `.pyx` | speeding up old projects step by step |
| nanobind / pybind11 | C++ | existing C++ code, drivers, full control |
| PyO3 + maturin | Rust | the same with more safety |
| ctypes / cffi | only Python | calling a finished C library |
| Warp, CuPy, PyTorch, JAX | Python | masses of equal work on the graphics card |

::: job In the interview
"When would you write a C++ extension, and what does it cost?" Good answer: only after measuring, for the one hot function or for existing C++ code. It costs: a compiler on each platform, wheels for every Python version, harder debugging, crashes instead of errors. And the trap question: *"I moved my small function to C++, and it became slower. Why?"* Because it's called a million times and each trip through the hatch costs something (around a tenth of a microsecond). Move the **loop** to the other side as well.
:::

::: can I can …
- [ ] say in which order I try the turbos
- [ ] explain why few big trips beat many small ones
- [ ] read a nanobind module and find the serving hatch
- [ ] name three dangers of C++ behind Python
- [ ] explain a Warp kernel with "the work of one point"
:::

::: quiz
Q: Why is the first call of an `@njit` function slow?
A: Numba translates it into machine code at that moment. From the second call on it's ready.
Q: Your C++ function gets a NumPy array of a camera picture. Is it copied?
A: Not with `nb::ndarray`: it gets the address and works in the same memory.
Q: A C++ function runs for two seconds, and meanwhile the whole program with all its threads stands still. Why?
A: It keeps the GIL. Release it for this time, as long as no Python object is touched.
Q: What does `wp.tid()` give?
A: The number of the point (thread) this copy of the kernel takes care of.
Q: What do you try *before* any of these tools?
A: Measure, then a better idea, then a library that exists already.
:::
