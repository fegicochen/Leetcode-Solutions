from collections import Counter
class Solution:
    def longestPalindrome(self, s: str) -> int:
        longest = 0
        single_char = False
        counts = Counter(s)
        for value in counts.values():
            if value % 2 == 0:
                longest += value
            else:
                single_char = True
                longest += (value - 1)
        if single_char:
            return longest + 1
        else:
            return longest
        
        # Time: O(n), Space: O(1)




        