class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        sorted_arr = sorted(arr)
        rank_map = {}
        rank = 1
        for n in sorted_arr:
            if n in rank_map:
                continue
            else:
                rank_map[n] = rank
                rank += 1
        
        res = []
        for n in arr:
            res.append(rank_map[n])
        
        return res
        # Time: O(n log n), Space: O(n)

"""
arr = [40,10,20,30]
sorted_arr = [10,20,30,40]
rank_map = {10:1, 20:2, 30:3, 40:4}
"""
        