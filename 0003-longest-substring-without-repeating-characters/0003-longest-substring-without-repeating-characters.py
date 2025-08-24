class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        l, r = 0, 0
        sub = set()
        while l <= r and r < len(s):
            if s[r] not in sub:
                sub.add(s[r])
                longest = max(longest, (r-l)+1)
                r += 1
            else:
                sub.remove(s[l])
                l += 1
        return longest

        # Time: O(n), Space: O(n)