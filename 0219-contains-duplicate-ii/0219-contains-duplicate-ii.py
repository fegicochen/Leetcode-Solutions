from collections import defaultdict
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        seen = dict()
        for i, v in enumerate(nums):
            if v in seen:
                j = seen[v]
                if abs(i - j) <= k:
                    return True
            
            seen[v] = i
            
        return False
        # Time: O(n), Space: O(n)
        