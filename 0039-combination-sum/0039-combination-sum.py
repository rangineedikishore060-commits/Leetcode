class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res = []
        path = []

        def dfs(start, remaining):
            if remaining == 0:
                res.append(path.copy())
                return
            for i in range(start, len(candidates)):
                val = candidates[i]
                if val > remaining:
                    break
                path.append(val)
                dfs(i, remaining - val)
                path.pop()

        dfs(0, target)
        return res