class Allocator:

    def __init__(self, n: int):
        self.mem_arr = [-1] * n
        self.mid_to_i = defaultdict(list)

    def allocate(self, size: int, mID: int) -> int:
        first_idx = -1
        free_count = 0
        for i, v in enumerate(self.mem_arr):
            if v == -1:
                free_count += 1

                if first_idx == -1:
                    first_idx = i

                if free_count == size:
                    for j in range(first_idx, first_idx + size):
                        self.mem_arr[j] = mID
                        self.mid_to_i[mID].append(j)

                    return first_idx

            else:
                free_count = 0
                first_idx = -1
        
        return -1
        # Time: O(n + s)
        """
        [1,1,3,4,4,4,1,-1,-1,-1]
        first_idx = 7
        free_count = 1
        """
        
    def freeMemory(self, mID: int) -> int:
        if mID in self.mid_to_i:
            count = len(self.mid_to_i[mID])

            for idx in self.mid_to_i[mID]:
                self.mem_arr[idx] = -1
            
            del self.mid_to_i[mID]
            return count
        
        return 0
        # Time: O(k)

# Your Allocator object will be instantiated and called as such:
# obj = Allocator(n)
# param_1 = obj.allocate(size,mID)
# param_2 = obj.freeMemory(mID)
"""
[1,2,-1,-1,-1,-1,-1,-1,-1,-1]
{mID:[indices]}
"""