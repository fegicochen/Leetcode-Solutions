class Solution:
    def findMin(self, nums: list[int]) -> int:
        l, r = 0, len(nums) - 1
        smallest = float('inf')

        while l <= r:
            mid = (l + r) // 2
            smallest = min(smallest, nums[mid])

            if nums[l] <= nums[mid]: # left side sorted
                if nums[l] < nums[r]: # min on left side
                    return min(smallest, nums[l])
                else: # mid on right side cuz right < left
                    l = mid + 1

            else: # right side sorted
                r = mid - 1 # min can only be what we found alrdy or on left of it

        return smallest

"""
[3,4,5,1,2]
min_val = 

[0,1,2,4,5,6,7]


[5,1,2,3,4]
 l.      r
"""
        