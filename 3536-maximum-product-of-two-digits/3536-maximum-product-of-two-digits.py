class Solution:
    def maxProduct(self, n: int) -> int:
        max1 = 0
        max2 = 0

        while n > 0:
            d = n % 10
            if d > max1:
                max2 = max1
                max1 = d
            elif d > max2:
                max2 = d

            n = n // 10

        return max1 * max2
        # Time: O(k), Space: O(1)


"""
Input: n = 124
n % 10 = 4
n // 10 = 12
Output: 8
"""
        