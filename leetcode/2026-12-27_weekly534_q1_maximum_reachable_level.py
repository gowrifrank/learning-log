# LeetCode Weekly Contest 534 - Q1. Maximum Reachable Level (Easy, 3 pt)
# Solved SOLO in the contest, Accepted.
#
# Task: you are at level x with t minutes.
#   going from level p to p+1 costs fastRate minutes if p < 70
#                                   slowRate minutes if p >= 70
#   a level only counts once its FULL time has passed, and 100 is the cap.
# Return the highest level reachable.
#
# The one idea: levels get bought one at a time, cheap ones first (below 70),
# then expensive ones (70 and up). You never "half buy" a level.


# --- Approach 1: SIMULATION, one level at a time (Gowri's contest code) ---
# Keep a running `time`. Each turn ask: can I still afford the NEXT level?
# If yes, pay for it and move up. If no, stop - and because the price only
# ever goes up (fast -> slow), once you cannot afford one you can never
# afford a later one either, so breaking is safe.
# The cap is the `while x < 100`. At most 100 turns.
# Time O(100) = O(1).  Space O(1).
class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        time = 0
        while x < 100:
            if x < 70:
                if time + fastRate <= t:
                    x += 1
                    time += fastRate
                else:
                    break
            elif x >= 70:
                if time + slowRate <= t:
                    x += 1
                    time += slowRate
                else:
                    break
        return x


# --- Approach 2: same simulation, tidied ---
# Two small cleanups to the code above, no change in behaviour:
#  * inside `while x < 100`, if `x < 70` is False then `x >= 70` is already
#    True, so `elif x >= 70:` can just be `else:` (one less test to read).
#  * instead of a running `time` that grows, count DOWN the minutes left.
#    `t -= rate` is one line and the test becomes the plain "can I pay?".
#  * pick the price first, then there is only one copy of the buy/stop code.
class Solution2:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while x < 100:
            rate = fastRate if x < 70 else slowRate
            if rate > t:          # cannot afford the next level
                break
            t -= rate
            x += 1
        return x


# --- Approach 3: BUY IN BULK with division (the optimal one) ---
# Nothing changes inside a price band, so there is no reason to walk level
# by level: work out how many levels of each price you can afford at once.
#
#   cheap band : levels x .. 69      -> at most (70 - x) levels at fastRate
#   slow  band : levels 70 .. 99     -> at most (100 - 70) levels at slowRate
#
# "How many can I buy with t minutes at `rate` each?" is just t // rate.
# Take the smaller of (how many I want, how many I can afford), pay for
# them, move on to the next band.
# Time O(1) - no loop at all.  Space O(1).  This is the interview answer.
class Solution3:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        if x < 70:                       # cheap band first
            want = 70 - x
            can = t // fastRate
            bought = min(want, can)
            x += bought
            t -= bought * fastRate
        if x >= 70:                      # slow band (only if the cheap band finished)
            want = 100 - x
            can = t // slowRate
            x += min(want, can)
        return x


# --- Approach 4: cost() + BINARY SEARCH ---
# Worth knowing because it is the shape of a LOT of harder problems:
# when "can I reach answer k?" is easy to check and the answer is monotonic
# (if k minutes are enough for level k, they are enough for every level
# below it), you can binary search the answer instead of deriving it.
#
# cost(level) = minutes needed to get from x up to `level`:
#   the levels below 70 cost fastRate each, the rest cost slowRate each.
# cost() only ever grows as `level` grows -> binary search for the biggest
# level whose cost still fits in t.
# Time O(log 100).  Space O(1).
class Solution4:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        def cost(level: int) -> int:
            fast_levels = max(0, min(level, 70) - x)      # levels bought at fastRate
            slow_levels = max(0, level - max(x, 70))      # levels bought at slowRate
            return fast_levels * fastRate + slow_levels * slowRate

        lo, hi = x, 100
        while lo < hi:
            mid = (lo + hi + 1) // 2      # +1: we are hunting the LAST true
            if cost(mid) <= t:
                lo = mid                  # mid is reachable, try higher
            else:
                hi = mid - 1              # too expensive, come down
        return lo


# --- Quick self-check ---
if __name__ == "__main__":
    import random

    cases = [
        ((68, 2, 5, 9), 71),     # example 1
        ((70, 2, 5, 12), 72),    # example 2
        ((68, 2, 5, 3), 69),     # not quite enough for the second cheap level
        ((68, 2, 5, 0), 68),     # no time at all
        ((99, 1, 1, 100), 100),  # the cap holds
        ((100, 1, 1, 100), 100), # already at the cap
        ((1, 1, 1, 10 ** 9), 100),
        ((69, 4, 4, 7), 70),     # one level only: 8 minutes would be needed for two
    ]
    for args, want in cases:
        for cls in (Solution, Solution2, Solution3, Solution4):
            got = cls().maxLevel(*args)
            assert got == want, (cls.__name__, args, got, want)

    # all four must agree on random inputs too
    random.seed(0)
    for _ in range(20000):
        args = (
            random.randint(1, 100),
            random.randint(1, 50),
            random.randint(1, 50),
            random.randint(0, 2000),
        )
        answers = {cls().maxLevel(*args) for cls in (Solution, Solution2, Solution3, Solution4)}
        assert len(answers) == 1, (args, answers)

    print("all four approaches pass (8 cases + 20000 random)")
