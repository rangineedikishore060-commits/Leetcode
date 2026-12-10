class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {nums[i]: i for i in range(len(nums))}
        for i in range(len(operations)):
            k = d.pop(operations[i][0])
            nums[k] = operations[i][1]
            d[operations[i][1]] =k
        return nums