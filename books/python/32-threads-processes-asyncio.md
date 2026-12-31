# Several things at once: threads, processes, asyncio
> Waiting and working are two different problems. So they need two different medicines.

::: story One waiter, ten tables
A good waiter serves ten tables. He takes the order at table one, brings it to the kitchen and does **not** stand there until it is cooked. He goes to table two. There is one waiter, and nobody waits long.

But in the kitchen lie ten sacks of onions, and each must be chopped. Here the cleverest waiter is no use. Here you need **ten hands with ten knives**.
:::

::: key The only question that matters
Is your program slow because it **waits** (network, disk, another program)? Or because it **calculates**?

| | Medicine |
|---|---|
| waiting, up to a few hundred things | threads |
| waiting, thousands of things | asyncio |
| calculating | processes, or NumPy, C++, the graphics card |
:::

## Waiting with threads

```py
import time
from concurrent.futures import ThreadPoolExecutor

def fetch(n):
    time.sleep(0.5)                  # stands for: a server that needs half a second
    return n

[fetch(i) for i in range(10)]                                # one after another
with ThreadPoolExecutor(max_workers=10) as pool:             # ten at once
    results = list(pool.map(fetch, range(10)))
```
```out
one after another   5.00 s
ten threads         0.50 s
```

`pool.map` works like the normal `map`, and the results come in the right order. That is all you need in nine cases out of ten.

## Calculating with threads? No.

The task: count the prime numbers up to 400,000, in four pieces.

```py
from concurrent.futures import ProcessPoolExecutor
parts = [(0, 100_000), (100_000, 200_000), (200_000, 300_000), (300_000, 400_000)]

if __name__ == "__main__":                                   # needed for processes!
    with ProcessPoolExecutor(4) as pool:
        print(sum(pool.map(count_primes, parts)))
```
```out
one after another   0.67 s
four threads        0.67 s      (the GIL: one wooden spoon for all)
four processes      0.38 s
```

A **process** is a complete second Python with its own memory and its own spoon. Then why not four times as fast? Because in this test the four had to share two real cores, and starting them costs time as well. Expect *less* than the number of workers, always.

| | Threads | Processes |
|---|---|---|
| memory | shared | separate, everything is copied (pickled) |
| start | very fast | slow |
| calculate in parallel | no (yes in the free-threaded edition) | yes |
| danger | two change the same thing at once | large data costs a lot of copying |

Rule: give processes **big** pieces of work and **small** pieces of data.

## Two hands in the same tin

```python
import threading
class Tin:
    def __init__(self):
        self.total = 0
        self.lock = threading.Lock()
    def put(self, x):
        with self.lock:                      # only one at a time in this room
            old = self.total                 # read
            self.total = old + x             # write

tin = Tin()
def work():
    for _ in range(20_000): tin.put(1)
threads = [threading.Thread(target=work) for _ in range(4)]
for t in threads: t.start()
for t in threads: t.join()                   # wait until all are done
print(tin.total)
```
```out
80000
```

Without the lock this can happen: A reads 100. B reads 100. A writes 101. B writes 101. Two rupees came, one is counted. This is called a **race condition**. It is nasty, because it happens only sometimes, and never when you look.

::: warn Deadlock
A holds the salt and waits for the sugar. B holds the sugar and waits for the salt. They stand there until the end of time. Remedy: everybody takes the locks in the **same order**, or, better, do not share at all: pass messages through a `queue.Queue`.
:::

```python
import queue
orders, done = queue.Queue(), []
def cook():
    while (o := orders.get()) is not None:   # None = closing time
        done.append(o.upper())
c = threading.Thread(target=cook); c.start()
for o in ["chai", "milk"]: orders.put(o)
orders.put(None); c.join()
print(done)
```
```out
['CHAI', 'MILK']
```

## asyncio: the waiter

One thread, thousands of tables. At every `await` a function says: *"I have to wait here. Somebody else may go on."*

```python
import asyncio

async def order(name, seconds):
    print(f"  {name}: ordered")
    await asyncio.sleep(seconds)             # free the waiter while waiting
    print(f"  {name}: served")
    return name

async def evening():
    return await asyncio.gather(order("curry", .03), order("chai", .01), order("rice", .02))

print(asyncio.run(evening()))
```
```out
  curry: ordered
  chai: ordered
  rice: ordered
  chai: served
  rice: served
  curry: served
['curry', 'chai', 'rice']
```

How far does that go? Ten thousand customers who each wait half a second:

```out
asyncio, 10 at once        0.50 s
asyncio, 10,000 at once    0.54 s
```

Ten thousand threads would not be possible in this comfort.

| Word | Meaning |
|---|---|
| `async def` | this function can pause |
| `await x` | pause here until x is done |
| `asyncio.gather(…)` | several at once, wait for all |
| `asyncio.TaskGroup()` | the same, but tidier: if one fails, the others are cancelled |
| `asyncio.timeout(5)` | give up after 5 seconds |
| `asyncio.Semaphore(20)` | no more than 20 at once: be polite to the server |

::: warn The waiter must never chop onions
`time.sleep(5)`, `requests.get(…)` or a long calculation inside an `async def` blocks **everybody**. In async code you need async tools (`asyncio.sleep`, `httpx.AsyncClient`), or `await asyncio.to_thread(func)` for the old kind.
:::

::: nv In robotics
A ROS 2 node is such a waiter: messages come in, small functions (callbacks) answer them. The same rule is valid: a callback that calculates for 200 ms makes the robot deaf for 200 ms. Heavy work goes into another thread, another process, or onto the graphics card.
:::

::: job In the interview
**"Thread or process?"** Start with the question *waiting or calculating*. **"What is a race condition?"** Tell the story with the tin. **"What does await do?"** It gives control back to the event loop until the result is there.
:::

::: can I can…
- decide between threads, processes and asyncio
- use a pool with map
- explain a race condition and a deadlock
- say what must never stand inside an async function
:::

::: quiz
Q: 500 web pages shall be fetched. Threads, processes or asyncio?
A: Threads or asyncio: it is all waiting. Processes would be a waste.
Q: 10,000 pictures shall be made smaller, in pure Python. And now?
A: Processes: it is calculating. (Or a library that works in C.)
Q: Why does the number of rupees go wrong without a lock?
A: Read and write are two steps. Another thread can slip in between.
Q: What happens to the others when somebody writes time.sleep(5) in an async function?
A: Everybody waits five seconds.
:::
