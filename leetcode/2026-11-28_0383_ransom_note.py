# LeetCode 383. Ransom Note (Easy)
# https://leetcode.com/problems/ransom-note/
# 2026-11-28: own code (dictionary COUNTING, Captain's Room pattern) + "use one up".
# Fixed on the way:
#   - 2nd loop walked magazine again → must walk ransomNote (the letters you NEED)
#   - dictionary[letter] in the 2nd loop → leftover name from loop 1; use let
#   - no "used up" check → count 0 is still IN the dict → add `or dictionary[let] == 0`
#   - dictionary.value() / .values(let) → one key's value is dictionary[let]
# `or` stops at the first True, so `not in` must come FIRST (no KeyError).
# Patterns: DICTIONARY COUNTING + USE ONE UP (-= 1) + EARLY EXIT

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        dictionary = {}
        for letter in magazine:
            if letter in dictionary:
                dictionary[letter] += 1
            else:
                dictionary[letter] = 1

        for let in ransomNote:
            if let not in dictionary or dictionary[let] == 0:
                return False
            else:                        # was elif let in dictionary (always True here)
                dictionary[let] -= 1

        return True

        # Way 2 (delete when used up): -= 1, then if it hits 0 → del dictionary[let];
        # the check becomes just `if let not in dictionary: return False`
