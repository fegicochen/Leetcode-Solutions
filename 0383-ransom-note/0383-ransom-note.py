from collections import Counter

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(magazine) < len(ransomNote):
            return False
        counts = Counter(magazine)
        for char in ransomNote:
            if counts[char] <= 0:
                return False
            else:
                counts[char] -= 1
        return True

        # Time: O(n), Space: O(1)
        

        