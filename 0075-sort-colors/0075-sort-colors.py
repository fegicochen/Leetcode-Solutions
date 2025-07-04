class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l = 0
        r = len(nums) - 1
        p = 0
        while l < r and p <= r:
            if nums[p] == 0:
                nums[l], nums[p] = nums[p], nums[l]
                l += 1
                p += 1
                continue
            if nums[p] == 1:
                p += 1
                continue
            if nums[p] == 2:
                nums[r], nums[p] = nums[p], nums[r]
                r -= 1
                continue

        
        """

        l = 1
        r = 1
        p = 2

        [0,1,2]


        """

        