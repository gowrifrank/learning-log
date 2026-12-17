# LeetCode 1221 - Split a String in Balanced Strings (Easy)
# https://leetcode.com/problems/split-a-string-in-balanced-strings/

class Solution:
    def balancedStringSplit(self, s: str) -> int:
        count = 0
        balance = 0
        for letter in s:
            if letter == "R":
                balance += 1
            else:
                balance -= 1
            if balance == 0:
                count += 1
        return count
