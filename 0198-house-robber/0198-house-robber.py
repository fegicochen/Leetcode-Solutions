class Solution:
    def rob(self, nums: list[int]) -> int:
        prev2, prev1 = 0, 0

        for n in nums:
            curr = max(prev2 + n, prev1)
            prev2 = prev1
            prev1 = curr
        
        return prev1
        # Time: O(n), Space: O(1)
    """
    [1,2,3,1]
           ^
    prev2 = 4
    prev1 = 4

    """


"""
[2,7,9,3,1]
     ^

prev2 = 2
prev1 = 7

curr = max(prev2 + n, prev1)
prev2 = prev1
prev1 = curr

return prev1

"""
        