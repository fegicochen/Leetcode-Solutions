class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        for i, c in enumerate(s):
            sub = set()
            while i < len(s) and s[i] not in sub:
                sub.add(s[i])
                longest = max(len(sub), longest)
                i += 1
        return longest