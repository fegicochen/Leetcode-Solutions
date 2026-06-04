# 1. Precompute the answers globally, outside the class.
# This runs exactly once when LeetCode loads your script, 
# not for every test case.
MAX_N = 100000
prefix_waviness = [0] * (MAX_N + 1)

for i in range(100, MAX_N + 1):
    s = str(i)
    w = 0
    # Check for peaks and valleys
    for j in range(1, len(s) - 1):
        if (s[j-1] < s[j] and s[j] > s[j+1]) or (s[j-1] > s[j] and s[j] < s[j+1]):
            w += 1
            
    # Keep a running total (prefix sum)
    prefix_waviness[i] = prefix_waviness[i - 1] + w

class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        # 2. Answer every test case in O(1) time
        return prefix_waviness[num2] - prefix_waviness[num1 - 1]