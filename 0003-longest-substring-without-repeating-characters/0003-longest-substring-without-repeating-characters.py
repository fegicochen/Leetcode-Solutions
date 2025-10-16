class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        l = 0
        best = 0

        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            best = max(best, r - l + 1)
            seen.add(s[r])
            
        return best

        # while l < n and r < n:
        #     if s[r] in seen:
        #         while s[l] != s[r]:
        #             seen.remove(s[l])
        #             l += 1
        #         l += 1
        #         seen.remove(s[r])
        #         best = max(best, r - l + 1)
        #     else:
        #         best = max(best, r - l + 1)
        #         seen.add(s[r])
        #         r += 1
        # return best


"""
Input: s = "abcabcbb"
                   l  
                   r
seen = {a,b,c}
best = 3

"""