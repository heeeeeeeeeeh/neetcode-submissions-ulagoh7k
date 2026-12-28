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
            elif (i, total) in memo:
                for suffix in memo[(i, total)]:
                    res.append(subset + suffix)
            else:
                start = len(res)
                for j in range(i, len(nums)):
                    s = total + nums[j]
                    if s > target:
                        break
                    subset.append(nums[j])
                    dfs(j, total + nums[j])
                    subset.pop()
                memo[(i, total)] = [c[len(subset):] for c in res[start:]]

        dfs(0, 0)
        return res