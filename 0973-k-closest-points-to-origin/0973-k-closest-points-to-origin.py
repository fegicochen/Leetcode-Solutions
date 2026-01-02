import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for x, y in points:
            d = x*x + y*y
            heap.append((d, [x, y]))

        heapq.heapify(heap)

        res = []
        
        for i in range(k):
            d, coord = heapq.heappop(heap)
            res.append(coord)
        
        return res
        # Time: O(n + k log n), Space: O(n)
        
        

        