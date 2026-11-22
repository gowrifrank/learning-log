# LeetCode 4120. Count Dominant Elements (Easy) · 🏆 Weekly Contest 529, Q1
# https://leetcode.com/problems/count-dominant-elements/
# 2026-11-22: solo, no AI, during the contest. Solved ✓ (2nd contest Q1 in two days).
# Dominant = >= the average of its neighbours. Three cases by POSITION: first (one neighbour),
# last (one neighbour), middle (two neighbours). A single item counts as dominant.
# Smart move: 2 * x >= left + right instead of x >= (left + right) / 2 → no decimals at all.
# Tips for later: "number" holds a POSITION, so "i" is a clearer name (focus area #1);
# the len(nums) == 1 check could sit BEFORE the loop as a GUARD CLAUSE.
# Patterns: GUARD CLAUSE + NEIGHBOUR COMPARE + COUNTING

class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        dominant_count = 0
        for number in range(len(nums)):
            if len(nums) == 1:
                dominant_count += 1
                return dominant_count

            if number == 0 and nums[number] >= nums[number + 1]:
                dominant_count += 1

            elif number == len(nums) - 1 and nums[number] >= nums[number - 1]:
                dominant_count += 1

            elif number > 0 and number < len(nums) - 1 and 2 * nums[number] >= nums[number - 1] + nums[number + 1]:
                dominant_count += 1

        return dominant_count
