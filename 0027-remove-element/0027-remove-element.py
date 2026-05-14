class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i = 0
        for j in range(len(nums)):
            if nums[j] != val:
                nums[i] = nums[j]
                i += 1
        
        return i
        # Time: O(n), Space: O(1)

"""
Input: nums = [0,1,2,2,3,0,4,2], val = 2
Output: 5, nums = [0,1,4,0,3,_,_,_]

[0,1,2,2,3,0,4,2]
[0,1,3,0,4,0,4,2]
           i
                 j

 if nums[j] != val:
    nums[i] = nums[j]
    i += 1
 j += 1
"""
        