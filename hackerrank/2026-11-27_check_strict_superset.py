# HackerRank: Check Strict Superset (Easy) · 🏅 Python GOLD (5 stars, 400 points)
# https://www.hackerrank.com/challenges/py-check-strict-superset/problem
# 2026-11-27: own code. Fixed on the way:
#   - setA was a list → set(...)
#   - set(value) not in setA asks "is this whole set ONE item in A?" → setA > set(value)
#   - printed once per set → ALL-MUST-PASS FLAG: start True, flip to False on a failure, print once after
#   - <= / flag starting False = "any passes", not "all pass"
# `not setA > x` = not (setA > x): the comparison runs first
# Patterns: SET MATHS (> strict superset) + ALL-MUST-PASS FLAG

setA = set(input().split())
sets = input()
count = 0
setlist = []
flag = "True"
while count < int(sets):
    setlist.append(input().split())
    count += 1
for value in setlist:
    if not setA > set(value):
        flag = "False"

print(flag)
