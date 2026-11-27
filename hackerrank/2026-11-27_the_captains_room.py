# HackerRank: The Captain's Room (Easy)
# https://www.hackerrank.com/challenges/py-the-captains-room/problem
# 2026-11-27: own idea + own code. All tests ✓ (10 points, 390/400 → 10 from Python gold).
# My idea: count every room in a dictionary; the room with count 1 is the captain (COUNTING pattern).
# First dictionary written fully by hand since the Day 07 struggle.
# Fixed on the way: if set(room) in uniquerooms < 2 → set("12") splits into characters, and
#   "x in s < 2" asks two questions (chained comparison). A set can't count → dictionary.
# Other ways: two sets (seen - repeated) · maths: (k * sum(set) - sum(list)) // (k - 1)
# Patterns: COUNTING (dictionary) + FILTER on .items()

k = input()
roomlist = input().split()
dictionary = {}
for room in roomlist:
    if room in dictionary:
        dictionary[room] += 1
    else:
        dictionary[room] = 1

for room, n in dictionary.items():
    if n == 1:
        print(room)
