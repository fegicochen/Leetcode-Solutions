class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        pal_length = 0
        best_l, best_r = 0, 0
        
        for i in range(n):
            # odd
            l, r = i, i
            while l >= 0 and r < n and s[l] == s[r]:
                if (r-l+1) > pal_length:
                    best_l, best_r = l, r
                    pal_length = r-l+1
                l -= 1
                r += 1
            # even
            l, r = i, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                if (r-l+1) > pal_length:
                    best_l, best_r = l, r
                    pal_length = r-l+1
                l -= 1
                r += 1
    
        return s[best_l: best_r+1]

        # Time: O(n^2), Space: O(1)
