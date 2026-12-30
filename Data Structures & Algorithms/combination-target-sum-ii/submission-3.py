class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []
        candidates.sort()
        def dfs(i, total):
            if total == target:
                res.append(subset.copy())
                return
            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j - 1]:
                    continue
                s = candidates[j] + total
                if s > target:
                    break
                subset.append(candidates[j])
                dfs(j + 1, s)
                subset.pop()

        dfs(0, 0)
        return res