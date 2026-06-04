class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        total = 0
        
        for i in range(num1, num2 + 1):
            if i < 100:
                continue
            
            # Extract digits mathematically without converting to a string
            temp = i
            right = temp % 10
            temp //= 10
            mid = temp % 10
            temp //= 10
            
            while temp > 0:
                left = temp % 10
                
                # Check if 'mid' is a peak or a valley
                if (mid < left and mid < right) or (mid > left and mid > right):
                    total += 1
                
                # Shift the window
                right = mid
                mid = left
                temp //= 10
                
        return total