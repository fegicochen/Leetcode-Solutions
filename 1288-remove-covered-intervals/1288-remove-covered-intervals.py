class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
    # Default sort: start ascending, end ascending
        intervals.sort() 
        
        # Keep track of the "top of the stack"
        prev_l, prev_r = intervals[0]
        count = 1
        
        for i in range(1, len(intervals)):
            l, r = intervals[i]
            
            # Condition 1: Completely covered by the previous interval
            if l <= prev_r and r <= prev_r:
                continue
                
            # Condition 2: Same start, but extends further (covers the previous one)
            elif l == prev_l and r > prev_r:
                # Instead of pop() and append(), we just update the end point.
                # The count stays the same because this new one replaces the old one.
                prev_r = r
                
            # Condition 3: A completely new interval that isn't covered
            else:
                count += 1
                prev_l = l
                prev_r = r
                
        return count
        # Time: O(n log n), Space: O(1)
            



"""
intervals =        [[1,4],[3,6],[2,8],[2,9],[3,7]]
sorted_intervals = [[1,4],[2,9],[2,8],[3,7],[10,11]]
covered_intervals = [[1,4],  ]
"""