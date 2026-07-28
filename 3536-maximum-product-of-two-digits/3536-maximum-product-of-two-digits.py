class Solution:
    def maxProduct(self, n: int) -> int:
        digits = []
        for d in str(n):
            digits.append(int(d))
        
        digits.sort()
        max1, max2 = digits[-1], digits[-2]
        return max1 * max2
        # Time: O(k log k), Space: O(k)


"""
Input: n = 124
Output: 8
digits = [1,2,4]
max1 = 4
max2 = 2
"""
        