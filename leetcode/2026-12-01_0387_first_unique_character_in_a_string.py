# LeetCode 387. First Unique Character in a String (Easy)
# https://leetcode.com/problems/first-unique-character-in-a-string/
# 2026-12-01: own code, first try (tight day). 0 ms.
# Own twist: loops over the letters and keeps a manual position counter instead of range(len(s)).
# Patterns: DICTIONARY COUNTING + SECOND PASS IN ORIGINAL ORDER + EARLY EXIT (return -1 after the loop)

class Solution:
    def firstUniqChar(self, s: str) -> int:
        stringlist = list(s)          # not used (can be deleted)
        dictionary = {}
        count = 0
        for char in s:
            if char in dictionary:
                dictionary[char] += 1
            else:
                dictionary[char] = 1

        for char in s:
            if dictionary[char] == 1:
                return count
            count += 1

        return -1
        # Same with positions: for i in range(len(s)): if dictionary[s[i]] == 1: return i
        # Or both at once: for i, char in enumerate(s):
