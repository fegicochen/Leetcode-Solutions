class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        start = []
        end = []
        n = len(intervals)

        for i in range(n):
            start.append(intervals[i][0])
            end.append(intervals[i][1])
        
        start.sort()
        end.sort()

        l, r = 0, 0
        groups = 0
        curr = 0

        while l < n:
            if start[l] <= end[r]:
                l += 1
                curr += 1
                groups = max(groups,curr)
            else:
                r += 1
                curr -= 1
        
        return groups

        # Time: O(n log n), Space: O(n)
            
            



"""
Input: intervals = [[5,10],[6,8],[1,5],[2,3],[1,10]]
Output: 3

[1,1,2,5,6]
 l
[3,5,8,10,10]
 r

"""