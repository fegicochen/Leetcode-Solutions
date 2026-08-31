from collections import defaultdict
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        seen = defaultdict(list)
        for i, v in enumerate(nums):
            if v in seen:
                j = seen[v][-1]
                if abs(i - j) <= k:
                    return True
            
            seen[v].append(i)
            
        return False
        # Time: O(n), Space: O(n)
        