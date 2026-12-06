class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        dictionary = {}
        for num in nums:
            if num in dictionary:
                dictionary[num] += 1
            else:
                dictionary[num] = 1

        for key, value in dictionary.items():
            if value == 1:
                return key
