class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0
        countmax = 0
        for number in nums:
            if number == 1:
                count += 1
            else:
                count = 0
            if countmax < count:
                countmax = count
        return countmax
