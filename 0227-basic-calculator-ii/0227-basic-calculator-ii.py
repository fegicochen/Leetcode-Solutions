class Solution:
    def calculate(self, s: str) -> int:
        total_sum = 0
        last_number = 0
        curr_val = 0
        sign = '+'
        
        for i, char in enumerate(s):
            if char.isdigit():
                curr_val = curr_val * 10 + int(char)
                
            if char in "+-*/" or i == len(s) - 1:
                if sign == '+':
                    total_sum += last_number
                    last_number = curr_val
                elif sign == '-':
                    total_sum += last_number
                    last_number = -curr_val
                elif sign == '*':
                    last_number = last_number * curr_val
                elif sign == '/':
                    last_number = int(last_number / curr_val)
                
                sign = char
                curr_val = 0
                
        # Add the very last number processed to the total
        total_sum += last_number
        return total_sum

"""
3+2*20-1*4
   c

3 + 4 - 4 = 3


total = 7

curr_val = 4
last_num
op = -

if - or + then reset curr to 0 and change op

do once more at end

"""
        