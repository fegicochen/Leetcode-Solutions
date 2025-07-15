from collections import Counter

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(magazine) < len(ransomNote):
            return False
        counts = Counter(magazine)
        for char in ransomNote:
            if char in counts:
                if counts[char] <= 0:
                    return False
                else:
                    counts[char] -= 1
            else:
                return False
        return True
        

        