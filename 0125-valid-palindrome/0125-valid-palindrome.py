class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned_s = ''.join(c for c in s if c.isalnum()).lower()
        return cleaned_s == cleaned_s[::-1]

        
        