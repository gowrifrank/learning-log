# How Python works inside
> Open the lid once, and many mysteries stop being mysteries.

::: story The kitchen behind the curtain
For months Meera has only seen Pixel's mouth: text goes in, text comes out. Today she asks: "What happens *behind* the curtain?"

"You sure?" writes Pixel. "Some people are happier without knowing how the chutney is made."

"I sell tea," says Meera. "I am not afraid of kitchens."
:::

## From text to action

```flow
your text | shop.py
tokens | words and signs
tree (AST) | who belongs to whom
bytecode | small, simple orders
the loop | does one order after another
```

Python *does* translate your program, only not into the language of the processor, but into **bytecode**: orders for an imaginary machine. A program written in C, the **interpreter**, carries them out one by one. (You have seen the folder `__pycache__`? There it keeps the translation, so that it is faster next time.)

```python
import dis
def bill(n, price):
    return n * price + 1
for order in dis.get_instructions(bill):
    print(order.opname, order.argrepr)
```
```out
RESUME
LOAD_FAST_LOAD_FAST n, price
BINARY_OP *
LOAD_CONST 1
BINARY_OP +
RETURN_VALUE
```

It is a **stack machine**: put `n` and `price` on the pile, multiply the two on top, put a 1 on it, add, give back what lies on top. (The exact orders differ from version to version. This is 3.13.)

Now you see why Python is slower than C. For one single `*`, the loop must fetch the order, look at what *kind* of things lie there (numbers? texts? your own class?), choose the right multiplication and build a new object for the result. The processor's actual multiplication is the smallest part.

Since Python 3.11 the interpreter **learns while running**: if it always sees two ints at one place, it swaps the general order for a special, faster one. Since 3.13 there is also a JIT compiler, which turns hot places into real machine code. It began as an experiment and is getting better from version to version.

## Everything is an object with a label

A Python integer is not 4 bytes. It is a small parcel: who am I (type), how many labels point to me, how long am I, and then the number.

```python
import sys
for x in (0, 1, 2**40, 1.5, "", "chai", [], [1, 2, 3], {}, (1, 2)):
    print(f"{str(x):<16}{type(x).__name__:<7}{sys.getsizeof(x):>4} bytes")
```
```out
0               int      28 bytes
1               int      28 bytes
1099511627776   int      32 bytes
1.5             float    24 bytes
                str      41 bytes
chai            str      45 bytes
[]              list     56 bytes
[1, 2, 3]       list     88 bytes
{}              dict     64 bytes
(1, 2)          tuple    56 bytes
```

A list does not hold the numbers. It holds **arrows** (8 bytes each) to the parcels. So a million numbers cost about 8 MB for arrows plus about 28 MB for parcels. NumPy keeps the bare numbers side by side: 8 MB, finished (chapter 34).

## Who cleans up?

Each object counts how many labels point to it. At zero it is gone at once. That is **reference counting**.

```python
class Cup:
    def __del__(self): print("  cup is washed")
a = Cup()
b = a
del a
print("one label gone, cup still there")
del b
print("after the second del")
```
```out
one label gone, cup still there
  cup is washed
after the second del
```

But two objects may point to **each other**. Then the counters never reach zero, although nobody needs them any more. For that there is a second cleaner, the **garbage collector**, who comes by from time to time and searches for such islands:

```python
import gc
gc.disable()
x, y = Cup(), Cup()
x.friend, y.friend = y, x              # a circle
del x, y
print("nobody can reach them, still there")
print("collected:", gc.collect() >= 2)
gc.enable()
```
```out
nobody can reach them, still there
  cup is washed
  cup is washed
collected: True
```

## The same object, or an equal one?

```python
a, b = int("256"), int("256")
c, d = int("257"), int("257")
print(a is b, c is d, c == d)
```
```out
True False True
```

Small whole numbers are needed so often that Python keeps them ready made and hands out the same one each time (here up to 256). This is a detail of the kitchen, and it may change at any time. So: compare values with `==`, and use `is` only for `None`.

## The GIL

The most famous three letters in Python: the **G**lobal **I**nterpreter **L**ock.

Counting labels goes wrong if two workers change the same counter at the same moment. The simple solution of 1992: there is **one** wooden spoon in the kitchen. Only the thread that holds the spoon may carry out bytecode. The others wait.

| | With the spoon (GIL) |
|---|---|
| four threads that **calculate** | not faster than one |
| four threads that **wait** (network, disk) | much faster: whoever waits puts the spoon down |
| NumPy, PyTorch, OpenCV | often put the spoon down while they calculate in C |

Since Python 3.13 there is a second edition **without** a GIL, the *free-threaded build*, and since 3.14 it is [officially supported](https://docs.python.org/3/whatsnew/3.14.html). You have to install it separately (`uv python install 3.14t`; the t stands for threads). In it, four threads really calculate on four cores; a single thread is a little slower. Whether it becomes the normal edition one day is still open.

## Names in a function are fast

A local name is a *numbered shelf*, a global name is a search in a dictionary. So in a very hot loop it can pay off to put things into a function and to make a method local (`push = heapq.heappush`). First measure, though (chapter 33).

## Attributes: where are they?

```python
class A:
    def __init__(self): self.x = 1
class B:
    __slots__ = ("x",)                  # only these shelves, no dictionary
    def __init__(self): self.x = 1
a, b = A(), B()
print(a.__dict__, hasattr(b, "__dict__"))
a.y = 2
try: b.y = 2
except AttributeError: print("B has no shelf for y")
```
```out
{'x': 1} False
B has no shelf for y
```

An ordinary object carries a dictionary, so it can take new fields at any time. `__slots__` gives this up and saves memory. That makes sense when you have millions of small objects.

::: job In the interview
**"What is the GIL?"** One lock: only one thread at a time runs Python bytecode. Bad for calculating in threads, no problem for waiting. Ways around: processes, libraries in C, or the free-threaded build. **"How does Python free memory?"** Counting references, plus a garbage collector for circles.
:::

::: can I can…
- describe the way from text to bytecode to the loop
- explain why Python is slower than C
- explain reference counting and why it needs a helper
- explain the GIL with the wooden spoon
:::

::: quiz
Q: What is stored in __pycache__?
A: The translated bytecode of imported modules.
Q: What does a list of a million ints hold?
A: A million arrows to int objects, not the numbers themselves.
Q: When does reference counting alone fail?
A: When objects point to each other in a circle.
Q: Do four threads make a pure Python calculation four times faster?
A: Not in the normal edition, because of the GIL. In the free-threaded edition they can.
:::
