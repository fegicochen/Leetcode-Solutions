class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def helper(start, end):
            rob1, rob2 = 0, 0

            for i in range(start, end):
                temp = max(nums[i] + rob1, rob2)
                rob1 = rob2
                rob2 = temp
            
            return rob2
        
        return max(helper(1, len(nums)), helper(0, len(nums) - 1))
        # Time: O(n), Space: O(1)