class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur = nums[0]
        best = nums[0]

        for n in nums[1:]:
                cur = max(n, cur + n)
                best = max(cur, best)
                
        return best

        # [8,-19,5,-4,20]
        #              ^
        # current_max = 21
        # current = 1
        

# [-2,1,-3,4,-1,2,1,-5,4]
#                      ^

# current_max = 6   
# current = 4 





        
