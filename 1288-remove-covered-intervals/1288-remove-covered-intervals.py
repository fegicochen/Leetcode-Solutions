class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort() 
        
        prev_l, prev_r = intervals[0]
        count = 1
        
        for i in range(1, len(intervals)):
            l, r = intervals[i]
            
            if l <= prev_r and r <= prev_r:
                continue
                
            elif l == prev_l and r > prev_r:
                prev_r = r
                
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