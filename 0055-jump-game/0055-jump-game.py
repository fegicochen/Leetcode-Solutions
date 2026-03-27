class Solution:
    def canJump(self, nums: List[int]) -> bool:
        if len(nums) == 1:
            return True

        n = len(nums) - 1
        index = 0
        steps = nums[0]
        while steps > 0:
            if (index + steps) >= n:
                return True
            index += 1
            steps = max(steps - 1, nums[index])
        
        return False
        # Time: O(n), Space: O(1)

"""
Input: nums = [3,2,1,0,4]

i = 3
steps = 0

algo:
len(nums) - 1 = 4
i = 0
cur = nums[i] = 2
while cur > 0:
    if i + cur >= n:
        return True
    i += 1
    cur -= 1
    cur = max(cur, nums[i])
return False
Output: true
"""
        