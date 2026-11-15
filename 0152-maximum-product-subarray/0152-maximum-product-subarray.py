class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        cur_max = nums[0]
        cur_min = nums[0]
        best = nums[0]

        for i in range(1, len(nums)):
            n = nums[i]
            temp_max = cur_max * n
            temp_min = cur_min * n

            cur_max = max(n, temp_max, temp_min)
            cur_min = min(n, temp_max, temp_min)

            best = max(best, cur_max)

        return best

"""
[2,-5,-2,-4,3]
          ^

cur_max = 24
cur_min = -240
best = 24


temp_max = 24
temp_min = -240
"""

            


"""
nums = [2,3,-2,4]
        ^
curr = 2

best = 2 * 3



"""     