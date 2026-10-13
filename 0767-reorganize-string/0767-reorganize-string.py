import heapq
from collections import Counter
class Solution:
    def reorganizeString(self, s: str) -> str:
        max_heap = []
        count = Counter(s)
        res = []

        for k, v in count.items():
            heapq.heappush(max_heap, (-v, k))
        
        new_val = None
        prev_char = None

        while max_heap:
            neg_val, char = heapq.heappop(max_heap)
            res.append(char)
        
            if prev_char and new_val > 0:
                heapq.heappush(max_heap, (-new_val, prev_char))

            new_val = -neg_val - 1
            prev_char = char
        
        if new_val > 0:
            return ''

        return ''.join(res)
    # Time: O(n), Space: O(n)
    
"""
heap = [  ]
2, a

res = [a,b,a]

val = 1
prev = a
"""





"""
max_heap = [(2,a),(1,b)]
"""
        