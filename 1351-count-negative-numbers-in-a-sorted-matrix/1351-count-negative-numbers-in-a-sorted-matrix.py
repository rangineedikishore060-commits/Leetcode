class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        cnt=0
        for i in range(len(grid)):
            l,r=0,len(grid[i])-1
            while(l<=r):
                mid = (l+r)>>1
                if grid[i][mid]<0:
                    r = mid-1
                else:
                    l = mid+1
            cnt += len(grid[i])-l
        return cnt