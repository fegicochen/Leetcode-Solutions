from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)
        max_freq = 0
        i, j = 0, 0
        longest = 0

        while j < len(s):
            count[s[j]] += 1
            max_freq = max(max_freq, count[s[j]])

            while (j - i + 1) - max_freq > k:
                count[s[i]] -= 1
                i += 1
        
            longest = max(longest, (j - i + 1))

            j += 1
        return longest
        # Time: O(n), Space: O(n)
"""
AABABBA
 i
    j

k = 1

count = {A: 2, B:2}
max_f = 3
longest = 4





if <= k good

while len window - maxfreq > k
i += 1
decrement freq

max ever is len of str
if k > len(s) return len(s)

brute force 
    - 2 for loop ignore k times not same




""" 