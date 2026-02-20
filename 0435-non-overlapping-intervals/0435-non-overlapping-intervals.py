class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # sort intervals
        asc_intervals = sorted(intervals, key = lambda x: x[1])
        print('asc_intervals:', asc_intervals)

        n = len(asc_intervals)
        non_overlapping = [asc_intervals[0]]
        removed = 0

        for j in range(1, n):
            if asc_intervals[j][0] < non_overlapping[-1][1]:
                removed += 1
                continue
            else:
                non_overlapping.append(asc_intervals[j])
        
        return removed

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


        