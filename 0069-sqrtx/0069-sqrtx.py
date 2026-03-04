class Solution:
    def mySqrt(self, x: int) -> int:
        l, r = 0, x

        while l <= r:
            m = (l + r) // 2
            squared = m * m

            if squared == x:
                return m
            elif squared > x:
                r = m - 1
            else:
                l = m + 1
        
        return r
        # Time: O(log n), Space: O(1)





"""
Input: x = 8
Output: 2

4^2 = 16
16

0 1 2 3 4 5 6 7 8
"""
        