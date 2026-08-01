class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = []
        for start, end in intervals:
            if not res:
                res.append([start,end])
                continue
            
            start0, end0 = res[-1]
            if start <= end0:
                res[-1] = [start0, max(end0, end)]
            else:
                res.append([start,end])

        return res
        # Time: O(n log n), Space: O(n)

"""
intervals = [[1,3],[2,6],[8,10],[15,18]]
[1,6]

sort
merge if 2 <= 3
left = 1
right = max of 3 and 6
"""

        