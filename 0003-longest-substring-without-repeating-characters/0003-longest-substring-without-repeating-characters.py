class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        max_len = 0
        for i in range(n):
            seen = set()
            for j in range(i, n):
                if s[j] in seen:
                    break
                seen.add(s[j])
                max_len = max(max_len, len(seen))
        
        return max_len
        # Time: O(n^2), Space: O(n)

"""
pwwkew
i
j
{}

Time: O(n^2), Space: O(n)
"""
