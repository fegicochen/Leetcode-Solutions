class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        def findWaviness(number):
            num = str(number)
            n = len(num)
            waviness = 0

            if n <= 2:
                return 0
            
            for i in range(1, n - 1):
                if (num[i] < num[i-1] and num[i] < num[i+1]) or (num[i] > num[i-1] and num[i] > num[i+1]):
                    waviness += 1
            
            return waviness
        
        total = 0
        for i in range(num1, num2+1):
            total += findWaviness(i)
        
        return total
        # Time: O(n*k), Space: O(1)