class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        intervals.sort()
        n = len(intervals)
        for i in range(1, n):
            start, end = intervals[i][0], intervals[i][1]
            prev_start, prev_end = intervals[i-1][0], intervals[i-1][1]
            if prev_end > start:
                return False
        
        return True
        # Time: O(n log n), Space: O(1)
        