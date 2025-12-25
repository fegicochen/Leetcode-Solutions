class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
        pos = 0
        total = 0
        for n in nums:
            pos += n
            if pos == 0:
                total += 1
        
        return total

        # Time: O(n), Space: O(1)
        