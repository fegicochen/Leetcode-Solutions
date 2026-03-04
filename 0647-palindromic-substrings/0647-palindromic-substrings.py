class Solution:
    def countSubstrings(self, s: str) -> int:
        p_strings = 0
        n = len(s)

        for i in range(n):
            # odd length
            l, r = i, i
            while l >= 0 and r < n and s[l] == s[r]:
                p_strings += 1
                l -= 1
                r += 1

            # even length
            l, r = i, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                p_strings += 1
                l -= 1
                r += 1

        return p_strings
        # Time: O(n^2), Space: O(1) 