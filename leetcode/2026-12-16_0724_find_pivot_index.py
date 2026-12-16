# LeetCode 724 - Find Pivot Index (Easy)
# https://leetcode.com/problems/find-pivot-index/

class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left = 0
        total = sum(nums)
        for i in range(len(nums)):
            right = total - left - nums[i]
            if right == left:
                return i
            left += nums[i]
        return -1
