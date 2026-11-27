# LeetCode 2405. Optimal Partition of String (Medium)
# https://leetcode.com/problems/optimal-partition-of-string/
# 2026-11-27: own code after the "boxes" walk-through. 0 ms.
# Fixed on the way:
#   - count = 0 → 1: one box is already open before the first letter ("abc" = 1 piece)
#   - the repeating letter was thrown away (add only in else) → it must start the NEW box
# Patterns: GREEDY (cut only when forced) + "seen before?" SET

class Solution:
    def partitionString(self, s: str) -> int:
        setting = set()
        count = 1
        for letter in s:
            if letter in setting:
                setting = set()
                setting.add(letter)
                count += 1
            else:
                setting.add(letter)
        return count

        # Tidier: add runs either way, so write it once after the if (no else)
        # if letter in setting:
        #     setting = set()
        #     count += 1
        # setting.add(letter)
