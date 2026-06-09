class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        lowest = min(nums)
        highest = max(nums)

        max_diff = highest - lowest

        return max_diff * k
        # Time: O(n), Space: O(1)
        
        