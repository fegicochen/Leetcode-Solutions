class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        longest_pal = ''
        for i in range(n):
            # odd
            l, r = i, i
            pal = ''
            while l >= 0 and r < n and s[l] == s[r]:
                pal = s[l:r+1]
                l -= 1
                r += 1
                longest_pal = max(pal, longest_pal, key=len)
            # even
            l, r = i, i + 1
            pal = ''
            while l >= 0 and r < n and s[l] == s[r]:
                pal = s[l:r+1]
                l -= 1
                r += 1
                longest_pal = max(pal, longest_pal, key=len)
    
        return longest_pal
