# LeetCode 217. Contains Duplicate (Easy) · Day 08 bonus
# https://leetcode.com/problems/contains-duplicate/
# 2026-11-24: own code, both ways. 0 ms.
# Way 2 (len + set) came first; Way 1 (the "seen before?" loop, Day 08 Ex 6) is the submitted one,
# because it can STOP at the first repeat instead of building the whole set.
# return False sits AFTER the loop: "no repeats" is only true once EVERY number has been checked.
# Cleaned up on the way (first draft mixed in three ideas):
#   - nums.sort() → not needed with a set (that's a different method: sort + compare neighbours)
#   - i < len(nums) and ... → always True inside range(len(nums)); that guard is for peeking at i + 1
#   - range(len(nums)) + nums[i] → for number in nums: (the position was never used)
# Patterns: SET FOR FAST `in` + EARLY EXIT ("seen before?")

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        newset = set()
        for number in nums:
            if number in newset:
                return True
            else:
                newset.add(number)
        return False

        # Way 2: a set drops the repeats, so a shorter set means a repeat existed
        # newset = set(nums)
        # if len(nums) == len(newset):
        #     return False
        # else:
        #     return True
        # Shorter still: return len(nums) != len(set(nums))
