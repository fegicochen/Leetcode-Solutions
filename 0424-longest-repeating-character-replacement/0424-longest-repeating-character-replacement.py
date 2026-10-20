from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        count = defaultdict(int)
        max_freq = 0
        i, j = 0, 0
        longest = 0

        while j < n:
            count[s[j]] += 1
            max_freq = max(max_freq, count[s[j]])

            while (j - i + 1) - max_freq > k:
                count[s[i]] -= 1
                i += 1
        
            longest = max(longest, (j - i + 1))

            j += 1
        return longest
"""
AABABBA
i
 j

k = 1

count = {A: 1}
max_f = 1
window = 1
longest = 0





if <= k good

while len window - maxfreq > k
i += 1
decrement freq

max ever is len of str
if k > len(s) return len(s)

brute force 
    - 2 for loop ignore k times not same




""" 