class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur = nums[0]
        best = nums[0]

        for n in nums[1:]:
                cur = max(n, cur + n)
                best = max(cur, best)
                
        return best

        # Time: O(n), Space: O(1)

        # [8,-19,5,-4,20]
        #              ^
        # cur = 21
        # best = 21





        
