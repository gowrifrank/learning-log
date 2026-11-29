# LeetCode 242. Valid Anagram (Easy)
# https://leetcode.com/problems/valid-anagram/
# 2026-11-29: own idea, TWO COUNTING DICTIONARIES compared with == (simpler than the hint's "use one up").
# Fixed on the way:
#   - KeyError: 0 → range(len(s)) made the POSITIONS the keys; loop over the letters instead
#   - TypeError int + str → dicts[lets] += lets added the LETTER; counting adds 1
#   - 2nd loop filled dicts instead of dictt
#   - lets == lett compared only the LAST letters → compare the whole dictionaries
# Two dicts are equal when they have the same keys with the same values, in any order.
# Patterns: DICTIONARY COUNTING ×2 + COMPARE (==)

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dicts = {}
        dictt = {}
        for lets in s:
            if lets in dicts:
                dicts[lets] += 1
            else:
                dicts[lets] = 1

        for lett in t:
            if lett in dictt:
                dictt[lett] += 1
            else:
                dictt[lett] = 1

        if dicts == dictt:
            return True
        else:
            return False
        # Shorter: return dicts == dictt
        # Other way: return sorted(s) == sorted(t)
