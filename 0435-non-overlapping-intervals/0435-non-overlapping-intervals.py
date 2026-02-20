class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0

        # sort intervals
        intervals.sort(key = lambda x: x[1])

        n = len(intervals)
        prev_end = intervals[0][1]
        removed = 0

        for j in range(1, n):
            if intervals[j][0] < prev_end:
                removed += 1
                continue
            else:
                prev_end = intervals[j][1]
        
        return removed
        # Time: O(n log n), Space: O(1)

"""
Example 1:

Input: intervals = [[1,2],[1,3],[2,3],[3,4]]
Output: 1

removed = 0
non-overlap = [[1,2], ]    [2,3]   j[0] < i[1]
                i           j
Example 2:

Input: intervals = [[1,2],[1,2],[1,2]]
Output: 2

Example 3:

Input: intervals = [[1,2],[2,3]]
Output: 0

"""


        