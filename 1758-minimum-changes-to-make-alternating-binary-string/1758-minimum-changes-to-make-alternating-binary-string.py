class Solution:
    def minOperations(self, s: str) -> int:
        # check even indices
        n = len(s)
        one_zero = 0
        zero_one = 0
        for i in range(n):
            # even
            if i % 2 == 0 and s[i] != '1':
                one_zero += 1
            # odd
            elif i % 2 == 1 and s[i] != '0':
                one_zero += 1

        for i in range(n):
            # even
            if i % 2 == 0 and s[i] != '0':
                zero_one += 1
            # odd
            elif i % 2 == 1 and s[i] != '1':
                zero_one += 1      
        
        return min(one_zero, zero_one)
        # Time: O(n), Space: O(1)

"""
s = "0100"
0101 1
1010 3
"""
        