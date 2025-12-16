import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = []
        for s in stones:
            heapq.heappush(max_heap,-s)
        
        while len(max_heap) >= 2:
            f_heavy = -heapq.heappop(max_heap)
            s_heavy = -heapq.heappop(max_heap)
            if f_heavy == s_heavy:
                continue
            else:
                diff = f_heavy - s_heavy
                heapq.heappush(max_heap, -diff)
        
        return -max_heap[0] if max_heap else 0
    
    # Time: O(n log n), Space: O(n)
