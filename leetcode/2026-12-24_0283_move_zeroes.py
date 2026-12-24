# LeetCode 283 - Move Zeroes (Easy)
# https://leetcode.com/problems/move-zeroes/
# Accepted 75/75 - runtime 716 ms (beats 6.41%), memory 20.44 MB
#
# Task: push every 0 to the end, keep the order of the other numbers,
# and change the list IN PLACE (no new list may be returned).


# --- Approach 1: append + remove (Gowri's solution, Accepted) ---
# For every 0 found: stick a 0 on the end, then remove the first 0
# in the list. The 0 travels from where it was to the back, and
# everything after it slides one step left, so the order is kept.
#
# Why it is correct: when the loop reaches position i, every 0 before i
# has already been sent to the back, so "the first 0 in the list" IS
# the one at position i. (Brute-tested on 3000 random lists: correct.)
#
# Why it is slow: .remove() has to search the list AND shift every item
# after it one step left, so each zero costs O(n) work.
# Time O(n * zeros) -> O(n^2) worst case.  Space O(1).
# That is the 716 ms / beats 6.41%.
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(len(nums)):
            if nums[i] == 0:
                nums.append(nums[i])
                nums.remove(nums[i])


# --- Approach 2: build the answer, then copy it back ---
# The easy way to think about it: the answer is "all the non-zeros, in
# order" followed by "as many zeros as there were". Build that list,
# then paste it over the old one with nums[:] = ... (the slice
# assignment is what keeps it in place; nums = ... would NOT).
# Time O(n).  Space O(n) extra - the only cost here.
class Solution2:
    def moveZeroes(self, nums: list[int]) -> None:
        kept = [x for x in nums if x != 0]
        zeros = len(nums) - len(kept)
        nums[:] = kept + [0] * zeros


# --- Approach 3: WRITE POINTER (the optimal one) ---
# One pointer reads (the for loop), one pointer writes.
# Walk the list once. Every time you read a non-zero, write it at
# position `write` and move `write` one step on. After the walk,
# positions 0..write-1 hold all the non-zeros in order, so fill the
# rest with zeros.
# Time O(n) - each item is touched twice at most.  Space O(1).
# This is the interview answer.
class Solution3:
    def moveZeroes(self, nums: list[int]) -> None:
        write = 0
        for num in nums:
            if num != 0:
                nums[write] = num
                write += 1
        for i in range(write, len(nums)):
            nums[i] = 0


# --- Approach 4: two pointers, swap (single pass) ---
# Same idea as 3, but instead of overwriting and filling later, swap
# the non-zero into place. Whatever was sitting at `write` (always a 0,
# once write has fallen behind) goes to where the non-zero came from,
# so the zeros collect at the back for free - no second loop.
# Time O(n), one pass.  Space O(1).
class Solution4:
    def moveZeroes(self, nums: list[int]) -> None:
        write = 0
        for read in range(len(nums)):
            if nums[read] != 0:
                nums[write], nums[read] = nums[read], nums[write]
                write += 1


# --- Quick self-check ---
if __name__ == "__main__":
    cases = [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0], [0]),
        ([0, 0, 1], [1, 0, 0]),
        ([1, 2, 3], [1, 2, 3]),
        ([0, 0, 0], [0, 0, 0]),
    ]
    for cls in (Solution, Solution2, Solution3, Solution4):
        for start, want in cases:
            nums = list(start)
            cls().moveZeroes(nums)
            assert nums == want, (cls.__name__, start, nums, want)
    print("all four approaches pass")
