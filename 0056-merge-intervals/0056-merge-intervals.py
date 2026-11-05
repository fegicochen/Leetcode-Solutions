class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()

        merged = []

        for start, end in intervals:
            if not merged:
                merged.append([start,end])
                continue
            
            last_start, last_end = merged[-1][0], merged[-1][1]

            if start <= last_end:
                merged[-1][1] = max(last_end, end)
            else:
                merged.append([start,end])
        
        return merged
        # Time: O(n log n), Space: O(n)
"""
intervals = [[1,3],[2,6],[8,10],[15,18]]
                           ^
merged = [[1,6],]

check merged[-1]

start time 2 <= end time 1, overlap. merge
new end time is max of end times of both
"""