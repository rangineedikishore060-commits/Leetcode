class Solution:
    def groupThePeople(self, groupSizes: list[int]) -> list[list[int]]:
        n = len(groupSizes)
        res = []
        used = [False] * n
        for i in range(n):
            if used[i]:
                continue
            ans = [i]
            used[i] = True
            cnt = 1
            for j in range(i + 1, len(groupSizes)):
                if not used[j] and groupSizes[i] == groupSizes[j] and cnt < groupSizes[i]:
                    ans.append(j)
                    used[j] = True
                    cnt += 1
            res.append(ans)
        return res