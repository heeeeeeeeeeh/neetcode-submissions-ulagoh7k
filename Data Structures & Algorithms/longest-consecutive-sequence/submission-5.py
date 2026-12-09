class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        maxL = 0
        while numSet:
            num  = numSet.pop()
            length = 1
            while num + length in numSet:
                numSet.remove(num + length)
                length += 1
            num -= 1
            while num in numSet:
                numSet.remove(num)
                length += 1
                num -= 1
            maxL = max(maxL, length)
        return maxL