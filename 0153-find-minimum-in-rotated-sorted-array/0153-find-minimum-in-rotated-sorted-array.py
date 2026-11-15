class Solution:
    def findMin(self, nums: list[int]) -> int:
        l, r = 0, len(nums) - 1
        smallest = float('inf')

        while l <= r:
            mid = (l + r) // 2
            smallest = min(smallest, nums[mid])

            if nums[mid] > nums[r]: # drop is on the right so go right side
                l = mid + 1
            
            else: # drop is on the left so go left side
                r = mid - 1

        return smallest

"""
[3,4,5,1,2]

[0,1,2,4,5,6,7]


[5,1,2,3,4]
 l.      r
"""
        