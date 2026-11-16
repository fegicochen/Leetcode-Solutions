class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [1] * n

        for i in range(1, n):
            best = 1
            for j in range(i):
                if nums[i] > nums[j]:
                    best = max(dp[j] + 1, best)
            
            dp[i] = best
        
        return max(dp)
        # Time: O(n^2), Space: O(n)

        