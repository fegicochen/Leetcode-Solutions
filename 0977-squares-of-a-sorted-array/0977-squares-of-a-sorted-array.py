class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n

        l, r = 0, n - 1

        for i in range(n - 1, -1, -1):
            l_squared = nums[l] * nums[l]
            r_squared = nums[r] * nums[r]
            if l_squared > r_squared:
                res[i] = l_squared
                l += 1
            else:
                res[i] = r_squared
                r -= 1
        
        return res

        # Time: O(n), Space: O(n)




"""
Input: nums = [-4,-1,0,3,10]
                     l      
                     r
Output: [0,1,9,16,100]

res = [0,1,9,16,100]
           i

"""
        