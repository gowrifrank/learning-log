# LeetCode 442. Find All Duplicates in an Array (Medium)
# https://leetcode.com/problems/find-all-duplicates-in-an-array/
# 2026-12-03: own code, first try. Accepted on the 3 sample cases (0 ms).
# Own idea: a set holds the numbers seen EXACTLY ONCE so far.
#   number already in the set  -> second time -> append to the answer and remove it
#   number not in the set      -> first time  -> add it
# Time: O(n) (one pass, set add/remove/in are fast).
# Space: NOT constant. The set can grow with the input, so this does not meet the
#   "constant auxiliary space" rule (LeetCode only checks the answer, so it is still accepted).
# Constant-space idea (try later): numbers are 1..n, so each number points to a position in
#   the same list; flip the sign there to mean "seen", and an already-negative spot means duplicate.
# Patterns: "SEEN BEFORE?" SET (toggle version)

class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        sets = set()
        finallist = []
        for number in nums:
            if number in sets:
                sets.remove(number)
                finallist.append(number)
            else:
                sets.add(number)

        return finallist
