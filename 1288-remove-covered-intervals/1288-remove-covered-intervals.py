class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        sorted_intervals = sorted(intervals)
        n = len(intervals)
        visited = set()
        count = n
        for i in range(n):
            for j in range(i + 1, n):
                if i in visited or j in visited:
                    continue
                if sorted_intervals[i][0] <= sorted_intervals[j][0] and sorted_intervals[i][1] >= sorted_intervals[j][1]:
                    count -= 1
                    visited.add(j)
                elif sorted_intervals[i][0] >= sorted_intervals[j][0] and sorted_intervals[i][1] <= sorted_intervals[j][1]:
                    count -= 1
                    visited.add(i)

        return count
        # Time: O(n^2), Space: O(n)