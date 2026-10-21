class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        curr_val = 0
        prev_sign = '+'

        for i, char in enumerate(s):
            if char.isdigit():
                curr_val = curr_val * 10 + int(char)
            
            if char in '+-*/' or i == len(s) - 1:
                if prev_sign == '+':
                    stack.append(curr_val)
                elif prev_sign == '-':
                    stack.append(-curr_val)
                elif prev_sign == '*':
                    stack.append(stack.pop() * curr_val)
                elif prev_sign == '/':
                    stack.append(int(stack.pop() / curr_val))
                
                prev_sign = char
                curr_val = 0
        
        return sum(stack)
        # Time: O(n), Space: O(n)

        
"""
32+2*20*3-1*4
32+120-4 = 148

32+2*20*3-1*4
            c

stack = [32, 120]
curr_val = 0
prev_sign = -

        
"""