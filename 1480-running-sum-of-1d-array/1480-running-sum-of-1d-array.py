class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        arr =[]
        cnt=0
        for i in nums:
            cnt+=i
            arr.append(cnt)
        return arr