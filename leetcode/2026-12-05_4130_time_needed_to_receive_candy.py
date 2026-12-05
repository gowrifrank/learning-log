# LeetCode 4130. Time Needed to Receive Candy (Medium)
# Biweekly Contest 197, Q1 — solved solo, 2026-12-05

class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        numChildren += 1  # Bob is the last child in the queue
        time = 0
        currentbag = 12
        adultsdone = 0
        childrendone = 0
        availableforchildren = 0

        while numChildren > 0:
            if numAdults >= 4:
                adultsdone = 4
            else:
                adultsdone = numAdults

            availableforchildren = currentbag - adultsdone
            if numChildren >= availableforchildren:
                childrendone = availableforchildren
            else:
                childrendone = numChildren

            numAdults -= adultsdone
            numChildren -= childrendone

            if numChildren > 0:
                time += 5

        return time
