# HackerRank: No Idea! (Medium)
# https://www.hackerrank.com/challenges/no-idea/problem
# 2026-11-23: own code from the STEP skeleton. 50/50 ✓
# +1 for each array item in A, -1 for each item in B, no change for the rest.
# My own idea: no int() needed. Everything stays text ("5" in {"5", "7"}), and we only ask
# "is it there?", never do maths. The one rule: the list, A and B must all be the same type.
# A and B are SETS, so each "in" check is instant (up to 100,000 numbers; lists would scan every time).
# Fixed on the way:
#   - list(input.split()) → input without () never RUNS, so .split is asked of a function
#     (AttributeError: 'builtin_function_or_method' ...) → input().split() (already a list, no list() needed)
#   - else: happiness -= 1 → "else" = everything NOT in A, so a number in neither set lost a point
#     → elif value in B: (ask the B question directly). Sample input passed anyway, so test "neither"!
# Patterns: SET FOR FAST `in` + ACCUMULATOR + if/elif (three cases: A, B, neither)

values = input().split()
inputlist = input().split()
A = set(input().split())
B = set(input().split())
happiness = 0

for value in inputlist:
    if value in A:
        happiness += 1
    elif value in B:
        happiness -= 1

print(happiness)
