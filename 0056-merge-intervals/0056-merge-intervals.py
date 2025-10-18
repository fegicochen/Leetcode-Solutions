class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []

        sorted_intervals = sorted(intervals, key=lambda x: x[0])
        n = len(sorted_intervals)
        merged = [sorted_intervals[0]]

        for i in range(1,n):
            if sorted_intervals[i][0] <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], sorted_intervals[i][1])
            else:
                merged.append(sorted_intervals[i])
                
        return merged

        # Time: O(n log n), Space: O(n)

"""
Input: intervals = [[1,4],[2,3]]
                            i
Output: [[1,4]]

merged = [[1,4],]

"""