class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        
        string_x = str(x)
        n = len(string_x)

        l, r = 0, n - 1

        while l < r:
            if string_x[l] != string_x[r]:
                return False

            l += 1
            r -= 1
        
        return True
        # Time: O(n), Space: O(n)



"""
less than 0 is false

while l < r:
121
 l
 r
"""