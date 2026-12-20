# LeetCode 1869 - Longer Contiguous Segments of Ones than Zeros (Easy)
# https://leetcode.com/problems/longer-contiguous-segments-of-ones-than-zeros/

# --- Approach 1: Two counters, one pass (Gowri's solution) ---
# Track current run + best run for both "1" and "0" simultaneously.
# O(n) time, O(1) space.
class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        one = zero = onemax = zeromax = 0
        for num in s:
            if num == "0":
                one = 0
                zero += 1
                if zero > zeromax:
                    zeromax = zero
            else:
                zero = 0
                one += 1
                if one > onemax:
                    onemax = one
        return onemax > zeromax


# --- Approach 2: Helper function (cleaner, same idea) ---
# Extract the "find longest run" logic into one reusable function.
# O(n) time, O(1) space.
def longest_run(s, ch):
    best = current = 0
    for c in s:
        if c == ch:
            current += 1
            best = max(best, current)
        else:
            current = 0
    return best

class Solution2:
    def checkZeroOnes(self, s: str) -> bool:
        return longest_run(s, "1") > longest_run(s, "0")


# --- Approach 3: Python split trick (most Pythonic) ---
# Split on "0" to get all groups of "1"s; split on "1" for "0"s.
# Max length of each group = longest run.
# O(n) time, O(n) space (creates new lists).
class Solution3:
    def checkZeroOnes(self, s: str) -> bool:
        ones_max  = max(len(x) for x in s.split("0"))
        zeros_max = max(len(x) for x in s.split("1"))
        return ones_max > zeros_max
