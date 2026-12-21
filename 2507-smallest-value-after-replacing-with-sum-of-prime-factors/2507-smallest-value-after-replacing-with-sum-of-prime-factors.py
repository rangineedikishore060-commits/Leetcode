class Solution:
    def smallestValue(self, n: int) -> int:
        while True:
            temp = n
            fact = 0
            d=2
            while d*d<=temp:
                while temp%d==0:
                    fact+=d
                    temp//=d
                d+=1
            if temp>1:
                fact+=temp
            if fact==n:
                return n
            n = fact