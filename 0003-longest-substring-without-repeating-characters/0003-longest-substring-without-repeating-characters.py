class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        max_len = 0
        i, j = 0, 0
        seen = set()

        while j < n:
            if s[j] not in seen:
                seen.add(s[j])
                max_len = max(max_len, len(seen))
                j += 1
            else:
                while s[j] in seen:
                    seen.remove(s[i])
                    i += 1
        
        return max_len
        # Time: O(n), Space: O(n)

"""
pwwkew
i
 j

{p}
max = 1

while j < len(s)
if j not in:
add
increment
max_len

if in:
while s[j] in
remove i
increment
"""
