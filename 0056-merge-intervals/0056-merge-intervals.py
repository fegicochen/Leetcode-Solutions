class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []
        sorted_intervals = sorted(intervals, key=lambda x:x[0])
        merged = [sorted_intervals[0]]
        for i in range(1,len(sorted_intervals)):
            if merged[-1][1] >= sorted_intervals[i][0]:
                merged[-1][1] = max(sorted_intervals[i][1], merged[-1][1])
            else:
                merged.append(sorted_intervals[i])
        return merged

    # Time: O(n log n), Space: O(n)


"""
[[1,4],[2,3]]
         i
merged = [[1,4]]



sort them first
Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
                            i
Output: [[1,6],[8,10],[15,18]]

merged = [[1,6],]
            l

            if merged[-1][1] >= intervals[i][0]:
                merged[-1][1] = intervals[i][1]
            else:
                merged.append(intevals[i])




"""


        