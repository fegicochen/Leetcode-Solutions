class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)
        total = 0
        for i in range(n):
            seen = set()
            for j in range(i, n):
                seen.add(nums[j])
                total += len(seen)**2
        
        return total
        # Time: O(n^2), Space: O(n)
""" 
total = 0
seen = {1}
[1,2,1]
 i
 j

 1 , 12, 121, 2, 21, 1
"""
                