from collections import Counter
class Solution:
    def longestPalindrome(self, s: str) -> int:
        count = Counter(s)
        length = 0
        added = False
        for value in count.values():
            if value % 2 == 0:
                length += value
            else:
                if added == False:
                    length += 1
                    added = True
                length += value - 1
        return length

        # Time: O(n), Space: O(1)
                



        