class Solution:
    def findLucky(self, arr: List[int]) -> int:
        best = -1
        count = Counter(arr)

        for k, v in count.items():
            if k == v:
                best = max(k, best)
        
        return best


"""
arr = [1,2,2,3,3,3]

count = {1:1,2:2,3:3}
"""
        