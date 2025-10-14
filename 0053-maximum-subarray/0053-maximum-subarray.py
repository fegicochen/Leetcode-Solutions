class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_max = nums[0]
        current = 0

        for n in nums:
            if n > current_max:
                current_max = max(n, current + n)
                current = max(n, current + n)
            else:
                current = max(current + n, n)
                current_max = max(current, current_max)

        return current_max

        # [8,-19,5,-4,20]
        #              ^
        # current_max = 21
        # current = 1
        

# [-2,1,-3,4,-1,2,1,-5,4]
#                      ^

# current_max = 6   
# current = 4 





        
