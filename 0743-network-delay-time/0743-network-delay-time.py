import heapq
from collections import defaultdict
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        g = defaultdict(list)
        for u, v, w in times:
            g[u].append((v,w))
        
        min_times = {}
        min_heap = [(0,k)]
        while min_heap:
            time, node = heapq.heappop(min_heap)

            if node in min_times:
                continue

            min_times[node] = time

            for v, w in g[node]:
                if v not in min_times:
                    heapq.heappush(min_heap, (w + time, v))
        
        if len(min_times.keys()) == n:
            return max(min_times.values())
        
        return -1
        # Time: O(E log V), Space: O(V + E)
        