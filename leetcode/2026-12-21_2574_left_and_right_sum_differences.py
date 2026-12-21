# LeetCode 2574 - Left and Right Sum Differences (Easy)
# https://leetcode.com/problems/left-and-right-sum-differences/

class Solution:
    def leftRightDifference(self, nums: list[int]) -> list[int]:
        finalarray = []
        leftsum = 0
        rightsum = 0
        for i in range(len(nums)):
            if i == 0 or i == len(nums) - 1:
                finalarray.append(abs(sum(nums) - nums[i]))
            else:
                leftsum += nums[i - 1]
                rightsum = abs(sum(nums) - nums[i] - leftsum)
                finalarray.append(abs(leftsum - rightsum))
        return finalarray
