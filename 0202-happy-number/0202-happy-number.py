class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        sum_square = n
        while True:
            curr_ss = 0
            for char in str(sum_square):
                i = int(char)
                curr_ss += i * i
            if curr_ss == 1:
                return True
            if curr_ss in seen:
                return False
            seen.add(curr_ss)
            sum_square = curr_ss


"""
curr_ss = 82
n = 19

sum_square = 1^2 + 9^2 = 82


"""
        