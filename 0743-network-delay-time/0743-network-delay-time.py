import heapq
from collections import defaultdict
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v,w))
        
        min_heap = [(0, k)]

        visited = set()
        total_time = 0

        while min_heap:
            time, node = heapq.heappop(min_heap)

            if node in visited:
                continue
            
            visited.add(node)
            total_time = max(total_time, time)

            if len(visited) == n:
                return total_time
            
            for neighbour, weight in graph[node]:
                if neighbour not in visited:
                    heapq.heappush(min_heap, (time + weight, neighbour))
        
        return total_time if len(visited) == n else -1




"""
adj list:
    connect edges

min heap to store least time taken to get to node and branch off of those first
[time taken, node]

visited set
total_time

bfs starting w k node and 0 time

once visited len is n, return total time




"""

        