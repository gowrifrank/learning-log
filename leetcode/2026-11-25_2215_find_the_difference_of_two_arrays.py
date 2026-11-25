# LeetCode 2215. Find the Difference of Two Arrays (Easy)
# https://leetcode.com/problems/find-the-difference-of-two-arrays/
# 2026-11-25: own code (Day 08 Ex 5 set maths again).
# Fixed on the way:
#   - set1 = set(nums1) ^ set(nums2) → did the maths TWICE (lines 3-4 and 6-7), so both sets became
#     {1, 3, 4, 6}, and set1 ^ set2 of two equal sets is empty → [[], []]
#   - ^ (everything except the overlap) → - (one circle minus the overlap = "in nums1 but NOT in nums2")
# Patterns: SET MATHS (-) + list(...) to turn a set back into a list

class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set1 = set(nums1)
        set2 = set(nums2)
        answer = []
        answer.append(list(set1 - set2))
        answer.append(list(set2 - set1))
        return answer
        # One line: return [list(set1 - set2), list(set2 - set1)]
