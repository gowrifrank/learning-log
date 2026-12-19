# LeetCode Biweekly Contest 198 Q1 - Sum of Subarray Extremum Ratios I
# Accepted: 995/995 test cases

class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        extreme_ratio = 0.0
        erlist = []
        max_val = 0
        min_val = 0
        for i in range(len(nums)):
            for j in range(len(nums)):
                if j >= i:
                    if nums[j] > max_val:
                        max_val = nums[j]
                    if min_val == 0:
                        min_val = nums[j]
                    if nums[j] < min_val:
                        min_val = nums[j]
                    extreme_ratio = max_val / min_val
                    erlist.append(extreme_ratio)
            max_val = 0
            min_val = 0
        return sum(erlist)
