from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)
        max_freq = 0
        l, r = 0, 0
        longest = 0

        while r < len(s):
            count[s[r]] += 1
            max_freq = max(max_freq, count[s[r]])

            if k >= (r - l + 1) - max_freq:
                longest = max(longest, (r - l + 1))
            else:
                count[s[l]] -= 1
                l += 1
                
            r += 1
        return longest
        # Time: O(n), Space: O(n)
"""
AABABBA
l
r

k = 1

count = {A: 2, B:2}
max_f = 3
longest = 4





if <= k good

while len window - maxfreq > k
l += 1
decrement freq

max ever is len of str
if k > len(s) return len(s)

brute force 
    - 2 for loop ignore k times not same




""" 