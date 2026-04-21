class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        res = []
        i = 0
        j = n

        while j < len(nums):
            res.append(nums[i])
            res.append(nums[j])
            i += 1
            j += 1
        
        return res
        # Time: O(n), Space: O(n)
        

"""
Input: nums = [2,5,1,3,4,7], n = 3
               i
                     j
Output: [2,3,5,4,1,7]
"""
        