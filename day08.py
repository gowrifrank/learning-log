# Day 08
# Part A
# Part 01 : Point

point = (7, 2)
x, y = point
print(f"x = {x}, y = {y}")
#point[0] = 1             TypeError: 'tuple' object does not support item assignment

# Part 02 : Swap

a = 5
b = 9
a, b = b, a
print(f"(a, b) is ({a}, {b})")

# Part 03 : Min and Max

def min_max(nums):
    low = min(nums)
    high = max(nums)
    return low, high
    #print(f"The Min and Max values are {low} and {high}")

low, high = min_max([8, 3, 11, 5])
print(f"The Min and Max values are {low} and {high}")

# Part B
# Part 04 : Unique Words

inputstring = input().split()
wordcount = len(inputstring)
print(f"There are {wordcount} words in the list")
wordset = set(inputstring)
print(f"Different Words: {len(wordset)}")

# Part 05 : Two Friends

me = {"chess", "music", "cricket", "coding"}
friend = {"music", "coding", "football"}
print(f"Hobbies you share: {me & friend}")
print(f"All Hobbies: {me | friend}")
print(f"The Ones Only you have: {me - friend}")
print(f"Hobbies that Ones only One of you has: {me ^ friend}")

# Part 06 : First Repeat

nums = [5, 1, 8, 1, 5, 3]
seen = set()
for i in range(len(nums)):
    if nums[i] not in seen:
        seen.add(nums[i])
    else:
        print(f"{nums[i]} is already present and is the first duplicate")
        break


