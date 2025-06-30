class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []

        for i in range(n):
            # skip duplicates of i
            if i > 0 and nums[i] == nums[i-1]:
                continue
            low = i + 1
            hi = n - 1
            while low < hi:
                total = nums[i] + nums[low] + nums[hi]
                if total == 0:
                    res.append([nums[i],nums[low],nums[hi]])
                    low += 1
                    hi -= 1
                    while low < hi and nums[low] == nums[low-1]:
                        low += 1
                    while low < hi and nums[hi] == nums[i+1]:
                        hi -= 1
                elif total < 0:
                    low += 1
                else:
                    hi -= 1
        return res

        # Time: O(n^2), Space: O(1)



