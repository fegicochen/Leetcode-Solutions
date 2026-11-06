import heapq
class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        intervals.sort()
        heap = []

        for start, end in intervals:
            if not heap:
                heapq.heappush(heap, end)
                continue
            
            if heap[0] <= start:
                heapq.heappop(heap)
                heapq.heappush(heap, end)
            else:
                heapq.heappush(heap,end)
        
        return len(heap)

        
"""
intervals = [[0,20],[0,30],[5,10],[15,20]]
                                   
rooms = 

start = 5
end of last = 30

min_heap = [20, 20, 30]

iterate thru intervals
add end time to min heap if smallest end_time  <= curr_start room is free pop and reuse it

if not
    - add end time of new

rooms = len(heap)

time: nlogn, space:O(n)

"""