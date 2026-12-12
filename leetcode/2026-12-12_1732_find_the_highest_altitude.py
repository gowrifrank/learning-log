class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        best = 0
        current = 0
        for altitude in gain:
            current += altitude
            if current > best:
                best = current
        return best
