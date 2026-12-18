# LeetCode 1304 - Find N Unique Integers Sum up to Zero (Easy)
# https://leetcode.com/problems/find-n-unique-integers-sum-up-to-zero/

class Solution:
    def sumZero(self, n: int) -> list[int]:
        result = list(range(1, n))
        result.append(-sum(result))
        return result
