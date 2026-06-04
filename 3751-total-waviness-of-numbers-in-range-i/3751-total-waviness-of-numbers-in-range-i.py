class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        def findWaviness(number: int) -> int:
            if number < 100:
                return 0
            
            waviness = 0
            # Get the rightmost digit
            right = number % 10
            number //= 10
            # Get the middle digit
            mid = number % 10
            number //= 10
            
            while number > 0:
                # Get the leftmost digit of the current triplet
                left = number % 10
                
                # Check for peak or valley
                if (mid < left and mid < right) or (mid > left and mid > right):
                    waviness += 1
                
                # Shift our window of digits to the left
                right = mid
                mid = left
                number //= 10
                
            return waviness
        
        total = 0
        for i in range(num1, num2 + 1):
            total += findWaviness(i)
        
        return total