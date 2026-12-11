class Solution:
    def busyStudent(self, startTime: list[int], endTime: list[int], queryTime: int) -> int:
        student = 0
        for i in range(len(endTime)):
            if queryTime <= endTime[i] and queryTime >= startTime[i] :
                student += 1
        return student
