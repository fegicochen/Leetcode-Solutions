class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l = r = 0
        n = len(nums)
        while r < n:
            if nums[r] != 0:
                nums[l] = nums[r]
                l += 1
            r += 1

        while l < n:
            nums[l] = 0
            l += 1
        
        # Time: O(n), Space: O(1)
        





"""
Input: nums = [0,1,0,3,12]

nums = [1,3,12,3,12]
              l
                   r

Output: [1,3,12,0,0]
"""