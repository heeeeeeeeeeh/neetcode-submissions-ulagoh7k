class Bar:
    def __init__(self, i, height):
        self.i = i
        self.height = height

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxA = 0
        n = len(heights)
        for i in range(n + 1):
            while stack and (n == i or heights[stack[-1]] >= heights[i]):
                height = heights[stack.pop()]
                width = i if not stack else i-stack[-1]-1
                maxA = max(maxA, height*width)
            stack.append(i)
        return maxA