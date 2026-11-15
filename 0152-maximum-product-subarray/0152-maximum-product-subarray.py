class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        if not nums:
            return 0
            
        best = nums[0]
        cur_max = nums[0]
        cur_min = nums[0]
        
        for i in range(1, len(nums)):
            n = nums[i]
            
            # Store cur_max * n in a temporary variable so we don't 
            # overwrite cur_max before calculating cur_min
            temp_max = cur_max * n
            temp_min = cur_min * n
            
            # The new max/min could be:
            # 1. The current number itself (starting a new subarray)
            # 2. The previous max * current number
            # 3. The previous min * current number (if both are negative)
            cur_max = max(n, temp_max, temp_min)
            cur_min = min(n, temp_max, temp_min)
            
            best = max(best, cur_max)
            
        return best

            


"""
nums = [2,3,-2,4]
        ^
curr = 2

best = 2 * 3



"""     