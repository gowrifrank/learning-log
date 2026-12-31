# Computers, programs and Python
> What is that machine doing all day, and who is telling it?

::: story The recipe on the wall
Uncle Raju is ill, and cousin Bittu must run the stall. Bittu has never made chai. So uncle Raju dictates a note, and Meera sticks it on the wall:

*1. Boil 1 litre of water. 2. Add 4 spoons of tea. 3. Wait 3 minutes. 4. Add half a litre of milk. 5. If the customer says "strong", wait 2 more minutes. 6. Pour. Repeat until the train leaves.*

Bittu follows the note, step by step, without thinking. The chai is perfect.

The note is a **program**. Bittu is the **computer**.
:::

## A program is a recipe

Look at the note again. It has only four kinds of instruction, and so has every program in the world:

| In the note | In a program | Chapter |
|---|---|---|
| "1 litre", "4 spoons" | **remember** a value | 3 |
| boil, add, pour | **do** something | all |
| "if the customer says strong" | **decide** | 7 |
| "repeat until the train leaves" | **repeat** | 8 |

Remember, do, decide, repeat. A game, a bank and a rocket are made of these four. The art is the order.

## What is inside the computer

```layers
The program | the recipe on the wall
Processor (CPU) | Bittu: does one tiny step after the other, billions per second
Memory (RAM) | the counter: things you need now, quick to reach, empty when the light goes out
Disk | the store room: slow, big, keeps things over night
```

The processor understands only numbers, and only very small steps: *take the number from here, add the number from there, put it back.* Nobody wants to write a game like that. So people invented **programming languages**: something between human words and processor numbers.

## Where Python comes in

```flow
You write | print("Hello")
Python reads it | checks the grammar
Python does it | thousands of tiny processor steps
You see | Hello
```

**Python** is two things with one name:

1. a **language**: rules for how to write instructions,
2. a **program** on your computer (the *interpreter*) that reads your file from top to bottom and does what it says.

Guido van Rossum released it in 1991. The name does not come from the snake. It comes from the British comedy group *Monty Python*. The snake moved in later and stayed.

## Why Python first?

The same small job, twice. First in C++:

```cpp
#include <iostream>
int main() {
    std::cout << "Hello, platform 1!" << std::endl;
    return 0;
}
```

Now in Python:

```python
print("Hello, platform 1!")
```
```out
Hello, platform 1!
```

| Good at | Not so good at |
|---|---|
| easy to read, short, friendly to beginners | pure speed: a simple loop is many times slower than in C++ |
| artificial intelligence, data, science, robots | phone apps and the browser |
| huge collection of ready-made packages | programs that must fit into a tiny chip |

"But if it is slow, why does all of AI use it?" Because Python gives the orders and fast C++ and GPU programs carry the bricks. The boss does not need to run. You will build such a pair yourself in chapters 34 and 37.

## Reading a program aloud

You can already read this one. Try it before you look at the explanation.

```python
glasses = 3
price = 12
total = glasses * price
if total > 30:
    print("Take one biscuit for free!")
print("Please pay", total, "rupees")
```
```out
Take one biscuit for free!
Please pay 36 rupees
```

*"Remember that glasses is 3 and price is 12. Total is glasses times price. If total is more than 30, say: take a biscuit. Then say: please pay."* The star `*` means *times*. The spaces before the first `print` show that this line belongs to the `if`.

::: warn The equals sign is not from the maths lesson
`price = 12` does not say "price is equal to 12". It is an order: **put 12 into the box called price.** From right to left. Chapter 3 makes this clear for ever.
:::

::: try Be the computer
Write the recipe for putting on shoes. Give it to somebody who does *exactly* what you wrote. "Put your foot in the shoe": which foot? which shoe? is it open? You will laugh, and you will understand Pixel.
:::

::: job In the interview
**"Is Python compiled or interpreted?"** Both, a little. Python first translates your file into *bytecode*, small steps for an imagined machine. Then the interpreter runs those steps one by one. Newer versions can also turn the busiest parts into real machine code while the program runs. Chapter 31 opens the bonnet.
:::

::: can I can…
- explain "program" with a recipe
- name the four kinds of instruction
- tell the difference between processor, memory and disk
- say why AI uses Python although it is slow
:::

::: quiz
Q: What are the four things that every program is made of?
A: Remember, do, decide, repeat.
Q: You switch the computer off. What is lost: memory or disk?
A: Memory (RAM). The disk keeps its contents.
Q: What does `total = glasses * price` do?
A: It multiplies glasses by price and puts the result into the box called total.
Q: Python is slow, but AI is written with it. How does that fit together?
A: Python gives the orders. The heavy work is done by fast C++ and GPU programs behind it.
:::
