class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)
        total = 0
        for i in range(n):
            for j in range(i + 1, n + 1):
                sub = nums[i:j]
                distinct = set(sub)
                total += len(distinct)**2
        
        return total
        # Time: O(n^3), Space: O(n)
                