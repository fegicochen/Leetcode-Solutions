class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSub = float('-inf')
        curSum = 0

        for n in nums:
            if curSum < 0:
                curSum = 0
            curSum += n
            maxSub = max(maxSub, curSum)
        return maxSub

"""
best = 6
cur = 5  
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
                                   n
Output: 6
"""
        