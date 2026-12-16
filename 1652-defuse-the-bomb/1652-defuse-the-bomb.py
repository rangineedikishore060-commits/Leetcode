class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n = len(code)
        res=[0]*n
        if k==0: return res
        for i in range(n):
            cnt=0
            if k>0:
                for j in range(1,k+1):
                    cnt+=code[(i+j)%n]
            else:
                for j in range(1,-k+1):
                    cnt+=code[(i-j)%n]
            res[i] = cnt
        return res


        
            