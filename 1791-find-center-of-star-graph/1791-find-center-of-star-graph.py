class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # freq = {}
        # for i in edges:
        #     for j in i:
        #         if j in freq:
        #             freq[j]+=1
        #         else:
        #             freq[j] = 1
        # return max(freq ,key = freq.get)
        first_edge, second_edge=edges[0],edges[1]
        return first_edge[0] if first_edge[0] in second_edge else first_edge[1]