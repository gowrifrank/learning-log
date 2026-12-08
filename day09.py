
# Day 09
# Part 01 & 02 : Write, Read and Count Lines

with open("name.txt", "w") as f:
    f.write("Jensen Huang\n")
    f.write("Sam Altman\n")
    f.write("Robert Pattinson\n")

count = 0

with open("name.txt") as f:
    for line in f:
        print(line.strip())
        count += 1
print(f"There are {count} lines in the file")

# Part 03 : Append

with open("name.txt", "a") as f:
    f.write("Gowri Sankar\n")

with open("name.txt") as f:
    for line in f:
        print(line.strip())

# Part 04 : Score Keeper

with open("score.txt","w") as f:
    f.write("59\n")

value = 0

with open("score.txt") as f:
    for line in f:
        print(line.strip())
        value = int(line.strip())    

with open("score.txt", "w") as f:
    value += 10
    f.write(str(value))

with open("score.txt") as f:
    for line in f:
        print(line.strip())

# Part 05 : JSON Round Trip

import json

bestprice = 0
bestfruit = "none"
fruits = {
    "apple" : 10,
    "orange" : 8,
    "mango" : 12
}

with open("prices.json", "w") as f:
    json.dump(fruits, f)

with open("prices.json") as f:
    loaded = json.load(f)
for key, value in loaded.items():
    if value > bestprice:
        bestprice = value
        bestfruit = key
print(f"The Best Fruit {bestfruit} costs {bestprice} USD")

# Part 06 : Word Counter -> JSON

import json
sentence = "I am successful I get abundant opportunities I am happy I am grateful for my life I am manifesting to become the best in the world I am getting a dream run of my life in 2027"
dictionary = {}

with open("dictionarycounting.json", "w") as f:
    json.dump(sentence, f)

with open("dictionarycounting.json") as f:
    jsonsen = json.load(f)
    jsonlist = jsonsen.split()

    for word in jsonlist:
        if word in dictionary:
            dictionary[word] += 1
        else:
            dictionary[word] = 1

with open("dictionarycounting.json", "w") as f:
    json.dump(dictionary, f)

with open("dictionarycounting.json") as f:
    loaded = json.load(f)
    for key, value in loaded.items():
        print(f"The word {key} appears {value} times")

# Bonus: dump a set
with open("set_test.json", "w") as f:
    json.dump(list({1, 2, 3}), f)