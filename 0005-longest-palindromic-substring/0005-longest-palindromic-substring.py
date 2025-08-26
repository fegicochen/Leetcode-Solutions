class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        longest_pal = ''
        pal_length = 0
        
        for i in range(n):
            # odd
            l, r = i, i
            while l >= 0 and r < n and s[l] == s[r]:
                if (r-l+1) > pal_length:
                    longest_pal = s[l:r+1]
                    pal_length = r-l+1
                l -= 1
                r += 1
            # even
            l, r = i, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                if (r-l+1) > pal_length:
                    longest_pal = s[l:r+1]
                    pal_length = r-l+1
                l -= 1
                r += 1
    
        return longest_pal
