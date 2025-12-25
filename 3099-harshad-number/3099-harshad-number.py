class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        string_x = str(x)
        s = 0
        for ch in string_x:
            s += int(ch)
        
        if (x % s) == 0:
            return s
        else:
            return -1
        
        # Time: O(n), Space: O(1)