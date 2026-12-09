class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        x1 = len(word1)
        x2 = len(word2)
        count = 0
        finalstring = ""
        if x1 > x2:
            count = x1
        else:
            count = x2
        for i in range(count):
            if i < x1 and i < x2:
                finalstring += word1[i]
                finalstring += word2[i]
            elif x1 > x2:
                finalstring += word1[i]
            elif x2 > x1:
                finalstring += word2[i]
        return str(finalstring)
