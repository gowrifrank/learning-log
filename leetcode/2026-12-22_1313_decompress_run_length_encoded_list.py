# LeetCode 1313 - Decompress Run-Length Encoded List (Easy)
# https://leetcode.com/problems/decompress-run-length-encoded-list/
# Accepted 53/53 · 0 ms (beats 100%)

# --- Approach 1: Pair index, extend (Gowri's solution) ---
# i counts PAIRS (0, 1, 2...), so the pair lives at 2*i and 2*i+1.
# len(nums) // 2 because each pass eats two items.
# O(total output) time, O(1) extra space.
class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        decompressedlist = []
        frequency = 0
        value = 0
        for i in range(len(nums) // 2):
            frequency = nums[2 * i]
            value = nums[2 * i + 1]
            decompressedlist.extend([value] * frequency)
        return decompressedlist


# --- Approach 2: Step the range by 2 (no multiplying) ---
# i lands directly on 0, 2, 4..., so the pair is nums[i], nums[i+1].
# Same cost; one less thing to get wrong.
class Solution2:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        answer = []
        for i in range(0, len(nums), 2):
            answer.extend([nums[i + 1]] * nums[i])
        return answer


# --- Approach 3: Walk the pairs directly with zip (most Pythonic) ---
# nums[::2]  = every even position  = the frequencies
# nums[1::2] = every odd position   = the values
# zip pairs them up, so no index arithmetic at all.
class Solution3:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        answer = []
        for freq, val in zip(nums[::2], nums[1::2]):
            answer.extend([val] * freq)
        return answer


# --- Approach 4: One-line comprehension (same idea as 3, compressed) ---
class Solution4:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        return [val
                for freq, val in zip(nums[::2], nums[1::2])
                for _ in range(freq)]
