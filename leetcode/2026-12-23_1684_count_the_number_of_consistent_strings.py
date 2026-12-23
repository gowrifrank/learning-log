# LeetCode 1684 - Count the Number of Consistent Strings (Easy)
# https://leetcode.com/problems/count-the-number-of-consistent-strings/
# Accepted 74/74

# --- Approach 1: FLAG pattern (Gowri's solution) ---
# Reset the flag at the top of each word, trip it on the first bad
# letter, break early. Count the words that never tripped it.
# O(total letters) time, O(1) extra space.
class Solution:
    def countConsistentStrings(self, allowed: str, words: list[str]) -> int:
        dictionary = set(allowed)
        finalcount = 0
        flag = 0
        for word in words:
            flag = 0
            for letter in word:
                if letter not in dictionary:
                    flag = 1
                    break
            if flag == 0:
                finalcount += 1
        return finalcount


# --- Approach 2: all() replaces the flag ---
# all(...) is True when every item passes, and it stops at the first
# failure on its own -- exactly what the flag + break was doing by hand.
class Solution2:
    def countConsistentStrings(self, allowed: str, words: list[str]) -> int:
        allowed_set = set(allowed)
        count = 0
        for word in words:
            if all(letter in allowed_set for letter in word):
                count += 1
        return count


# --- Approach 3: Set subset test (shortest honest version) ---
# set(word) <= allowed_set asks "is every letter of word inside
# allowed?" in one step. No loop over letters at all.
class Solution3:
    def countConsistentStrings(self, allowed: str, words: list[str]) -> int:
        allowed_set = set(allowed)
        return sum(1 for word in words if set(word) <= allowed_set)


# --- Approach 4: Set difference ---
# set(word) - allowed_set = the letters that are NOT allowed.
# Empty result (falsy) means the word is consistent.
class Solution4:
    def countConsistentStrings(self, allowed: str, words: list[str]) -> int:
        allowed_set = set(allowed)
        return sum(1 for word in words if not set(word) - allowed_set)
