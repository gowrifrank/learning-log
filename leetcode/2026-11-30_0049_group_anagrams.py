# LeetCode 49. Group Anagrams (Medium)
# https://leetcode.com/problems/group-anagrams/
# 2026-11-30: own code after the "key = sorted letters, value = list of words" walk-through.
# Fixed on the way:
#   - TypeError: list as a dict key (unhashable) → "".join(...) turns the sorted list into a string key
#   - dictionary = 1 replaced the WHOLE dict with a number → one entry is dictionary[key]
#   - string = "".join(...) overwrote the real word → keep it, use a new name (key)
#   - one shared mainlist mixed the groups (words arrive mixed up) → one LIST PER KEY inside the dict
#   - counting (+= 1) → grouping (.append): same if/else shape, the value is a list
# One key has ONE value, but that value can be a LIST holding many words.
# Patterns: DICTIONARY OF LISTS (GROUPING) + SORTED LETTERS AS THE KEY

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dictionary = {}
        for string in strs:
            inpstr = list(string)
            inpstr.sort()
            key = "".join(inpstr)
            if key in dictionary:
                dictionary[key].append(string)
            else:
                dictionary[key] = [string]

        return list(dictionary.values())
        # Shorter key: key = "".join(sorted(string))
