# LeetCode 2785. Sort Vowels in a String (Medium)
# https://leetcode.com/problems/sort-vowels-in-a-string/
# 2026-11-23: own code from the STEP skeleton. 2216/2216, 78 ms.
# Pull the vowels out → sort → walk the positions and drop them back in, in order (counter i).
# Fixed on the way:
#   - newstring = [] then newstring = s → the list got REPLACED by the string → TypeError: 'str' object does
#     not support item assignment → newstring = list(s) (strings are immutable: Mutations!)
#   - vowel in 'aeiou' or 'AEIOU' → ALWAYS True (the `or` trap, 2nd time) → one string: in 'aeiouAEIOU'.
#     Adding brackets (vowel in 'aeiou') or ('AEIOU') changes nothing: 'AEIOU' alone still counts as True
#   - str(newstring) → "['E', 'O', ...]" (the list's printout as text) → "".join(newstring)
# Patterns: CONVERT → CHANGE → CONVERT BACK + SORT FIRST + a "next one" counter (like 1561)

class Solution:
    def sortVowels(self, s: str) -> str:
        # STEP 1: collect all the vowels from s into a list (loop + "in" check + append)
        # STEP 2: sort that list
        # STEP 3: turn s into a list of letters (strings can't be changed - Mutations!)
        # STEP 4: walk the positions; every time you meet a vowel spot,
        #         put in the NEXT sorted vowel (keep a counter for "which one is next")
        # STEP 5: join the letters back into a string and return it
        stringlist = []
        newstring = list(s)
        i = 0
        for vowel in s:
            if vowel in 'aeiouAEIOU':
                stringlist.append(vowel)
        stringlist.sort()
        for pos in range(len(s)):
            if newstring[pos] in 'aeiouAEIOU':
                newstring[pos] = stringlist[i]
                i += 1
        return "".join(newstring)
