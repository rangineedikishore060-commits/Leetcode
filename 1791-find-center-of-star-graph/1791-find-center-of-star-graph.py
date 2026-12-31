class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        freq = {}
        for i in edges:
            for j in i:
                if j in freq:
                    freq[j]+=1
                else:
                    freq[j] = 1
        return max(freq ,key = freq.get)