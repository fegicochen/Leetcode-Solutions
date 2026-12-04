class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        return l
        # Time: O(log n), Space: O(1)



"""
Input: nums = [1,3,5,6], target = 7
                     l 
                 m
                     r
Output: 4


Input: nums = [1,3,5,6], target = 2
                 l 
                 m 
               r      r
Output: 1
"""

        