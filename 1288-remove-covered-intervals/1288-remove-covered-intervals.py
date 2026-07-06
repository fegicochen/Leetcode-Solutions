class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        sorted_intervals = sorted(intervals)
        covered_intervals = []

        for l, r in sorted_intervals:
            if not covered_intervals:
                covered_intervals.append([l, r])
                continue
            if l <= covered_intervals[-1][1] and r <= covered_intervals[-1][1]:
                continue
            elif l == covered_intervals[-1][0] and r > covered_intervals[-1][1]:
                covered_intervals.pop()
                covered_intervals.append([l, r])
            else:
                covered_intervals.append([l, r])
        
        return len(covered_intervals)
            



"""
intervals =        [[1,4],[3,6],[2,8],[2,9],[3,7]]
sorted_intervals = [[1,4],[2,8],[2,9],[3,6],[3,7]]
covered_intervals = [[1,4],  ]
"""