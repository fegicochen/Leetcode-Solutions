from collections import defaultdict
import heapq

class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)

        for f, t, p in flights:
            graph[f].append((t, p))

        min_heap = [(0, -1, src)]
        min_stops = {}

        while min_heap:
            price_so_far, stops, node = heapq.heappop(min_heap)

            if node == dst:
                return price_so_far

            # if stops >= min_stops.get(node, float('inf')):
            #     continue
            
            min_stops[node] = stops

            for nei, price in graph[node]:
                if (stops + 1) <= k and (stops + 1) < min_stops.get(nei, float('inf')):
                    heapq.heappush(min_heap, (price_so_far + price, stops + 1, nei))
        
        return -1
"""                   1
                    0 -> 1 
                  5 |    /
                    V   /  1
              3 <-  2 <
                 1
      k = 1


      

heap = [(700, 1, 3)]

visited = [0, 1, 2, 3]



cheapest price - diktras

adj list graph

traverse thru graph w/ min heap w/ price so far [price_so_far, node, steps_so_far]

if more than k stops dont add to frontier


return -1 if dont find

time: O(v+e), space: O(n)
"""
        