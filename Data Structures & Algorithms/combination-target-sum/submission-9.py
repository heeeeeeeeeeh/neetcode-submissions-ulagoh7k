class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        dp = [[] for _ in range(target + 1)]
        dp[0] = [[]]

        for n in nums:
            for i in range(n, target + 1):
                for sub in dp[i - n]:
                    dp[i].append(sub + [n])

        return dp[target]
