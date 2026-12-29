class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # numslen = len(nums)
        # arr = set(nums)
        # arrlen = len(arr)
        # if numslen==arrlen:
        #     return False
        # else:
        #     return True
        s = set(nums)
        return len(s) != len(nums)