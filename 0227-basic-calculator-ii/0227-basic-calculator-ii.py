class Solution:
    def calculate(self, s: str) -> int:
        res = 0
        prev = 0
        curr = 0
        oper = '+'
        for i, v in enumerate(s):
            # if digit, add to curr number
            if v.isdigit():
                curr = curr * 10 + int(v)
            # if last index or operator, process, reset curr and oper
            if (not v.isdigit() and v != ' ') or i == len(s) - 1:
                if oper == '+':
                    res += prev
                    prev = curr
                elif oper == '-':
                    res += prev
                    prev = -curr
                elif oper == '*':
                    prev = prev * curr
                elif oper == '/':
                    prev = int(prev / curr)
                
                oper = v
                curr = 0

        return res + prev
        # Time: O(n), Space: O(1)
