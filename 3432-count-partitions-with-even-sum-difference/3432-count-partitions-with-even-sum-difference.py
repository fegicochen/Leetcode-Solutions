class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)

        if total % 2 == 1:
            return 0
        
        return n - 1

    # Time: O(n), Space: O(1)
