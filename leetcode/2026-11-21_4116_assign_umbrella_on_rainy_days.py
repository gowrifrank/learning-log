# LeetCode 4116. Assign Umbrella on Rainy Days (Easy) · 🏆 Biweekly Contest 196, Q1
# https://leetcode.com/problems/assign-umbrella-on-rainy-days/
# 2026-11-21: solo, no AI, during the contest. Solved ✓
# Smart guard: day < len(rain) - 1 is checked FIRST, so rain[day + 1] is never read past the end
# ("and" stops at the first False). Each side of "and" is a full question (the opposite of the "or" trap).
# "alice <= bob" covers "fewer OR tied → Alice" in one check.
# No "only Alice needs it" branch, and that's correct: if Alice needs it, rain[day] == 1, so Bob needs it too.
# Patterns: two COUNTERS + if/elif/else decision + ACCUMULATOR (answer list)

class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        finalarray = []
        alice = 0
        bob = 0
        for day in range(len(rain)):
            alice_needs = day < len(rain) - 1 and rain[day] == 1 and rain[day + 1] == 1
            bob_needs = rain[day] == 1

            if alice_needs and bob_needs:

                if alice <= bob:
                    finalarray.append("Alice")
                    alice += 1
                else:
                    finalarray.append("Bob")
                    bob += 1

            elif bob_needs:
                finalarray.append("Bob")
                bob += 1

            else:
                finalarray.append("None")
        return finalarray
