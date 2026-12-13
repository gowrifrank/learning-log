class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        str1 = str(num)
        str1 = str1[::-1]
        num1 = int(str1)
        str1 = str(num1)
        str2 = str1[::-1]
        num2 = int(str2)
        if num == num2:
            return True
        else:
            return False
