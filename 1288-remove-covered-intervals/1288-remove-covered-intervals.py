class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], -x[1]))

        count = 0
        max_end = -1
        
        for l, r in intervals:
            # If the current end is greater than the max end we've seen,
            # it extends further, so it is NOT covered.
            if r > max_end:
                count += 1
                max_end = r
        
        return count
        # Time: O(n log n), Space: O(n)
            



"""
intervals =        [[1,4],[3,6],[2,8],[2,9],[3,7]]
sorted_intervals = [[1,4],[2,8],[2,9],[3,6],[3,7]]
covered_intervals = [[1,4],  ]
"""