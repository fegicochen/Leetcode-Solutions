class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        start = -1
        end = -1
        l, r = 0, len(nums) - 1

        while l < r:
            m = (l+r) // 2
            if nums[m] >= target:
                r = m
            else:
                l = m + 1
        start = l if l < len(nums) and nums[l] == target else -1

        l, r = 0, len(nums) - 1
        while l < r:
            m = (l+r+1) // 2
            if nums[m] <= target:
                l = m
            else:
                r = m - 1
        end = l if l < len(nums) and nums[l] == target else -1

        return [start,end]

        # Time: O(log n), Space: O(1)

"""
[5,7,7,8,8,10]
       l        
       r
       m
l = 3
r = 4
"""