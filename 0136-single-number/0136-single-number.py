class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        res = 0
        for n in nums:
            res ^= n
        
        return res
        # Time: O(n), Space: O(1)
        