import gc

class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        # 1. Force clear LeetCode's background testing debris
        gc.collect() 
        
        total = 0
        
        # 2. Start at 100 or num1 to avoid the "if i < 100" check entirely
        for i in range(max(100, num1), num2 + 1):
            temp = i
            r = temp % 10
            temp //= 10
            m = temp % 10
            temp //= 10
            
            while temp > 0:
                l = temp % 10
                
                # 3. Pythonic chained comparisons (uses fewer stack references)
                # l < m > r checks for a peak
                # l > m < r checks for a valley
                if (l < m > r) or (l > m < r):
                    total += 1
                
                # 4. Tuple unpacking avoids needing an extra temporary variable
                r, m = m, l
                temp //= 10
                
        return total