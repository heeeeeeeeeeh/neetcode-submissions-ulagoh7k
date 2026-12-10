class Day:
    def __init__(self, i, temp):
        self.i = i
        self.temp = temp
class Solution:

    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        stack = []

        for i, temp in enumerate(temperatures):
            while stack and stack[-1].temp < temp:
                day = stack.pop()
                res[day.i] = (i-day.i)
            stack.append(Day(i, temp))
        return res
        