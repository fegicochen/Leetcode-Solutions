class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        cur_max = nums[0]
        cur_min = nums[0]
        best = nums[0]

        for n in nums[1:]:
            unknown1 = cur_max * n
            unknown2 = cur_min * n

            cur_max = max(n, unknown1, unknown2)
            cur_min = min(n, unknown1, unknown2)

            best = max(best, cur_max)

        return best

            


"""
nums = [2,3,-2,4]
        ^
curr = 2

best = 2 * 3



"""     