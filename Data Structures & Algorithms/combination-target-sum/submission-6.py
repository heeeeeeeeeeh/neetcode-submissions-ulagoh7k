class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []
        nums.sort()
        memo = {}
        def dfs(i, total):
            if total == target:
                res.append(subset.copy())
                return
            for j in range(i, len(nums)):
                s = total + nums[j]
                if s > target:
                    break
                subset.append(nums[j])
                dfs(j, total + nums[j])
                subset.pop()

        dfs(0, 0)
        return res