class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        intervals.sort()
        n = len(intervals)
        for i in range(1, n):
            start = intervals[i][0]
            prev_end = intervals[i-1][1]
            if prev_end > start:
                return False
        
        return True
        # Time: O(n log n), Space: O(1)
        