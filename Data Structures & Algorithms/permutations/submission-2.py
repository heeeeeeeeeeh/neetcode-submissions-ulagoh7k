class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def recurse(i):
            if i >= len(nums):
                res.append(nums[:])
                return 


            for j in range(i, len(nums)):
                nums[i], nums[j] = nums[j], nums[i]
                if i == len(nums)-1:
                    res.append(nums[:])
                else:
                    recurse(i + 1)
                nums[i], nums[j] = nums[j], nums[i]
        recurse(0)
        return res
        