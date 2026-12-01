# HackerRank: Sales by Match (Easy) · Problem Solving badge (154/200, 2 stars)
# https://www.hackerrank.com/challenges/sock-merchant/problem
# 2026-12-01: own code. The dictionary counting was right first time.
# Fixed on the way:
#   - key / 2 → 4.5 (half socks!) → // keeps only the whole part: 5 // 2 = 2
#   - print(count) → None in the output: a function must RETURN its answer
# Patterns: DICTIONARY COUNTING + FLOOR DIVIDE (//) for whole pairs

def sockMerchant(n, ar):
    dictionary = {}
    count = 0
    for sock in ar:
        if sock in dictionary:
            dictionary[sock] += 1
        else:
            dictionary[sock] = 1

    for key in dictionary.values():     # these are COUNTS, not keys (better name: amount)
        count += key // 2

    return count
