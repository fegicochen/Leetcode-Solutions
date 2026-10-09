class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        p1 = len(num1) - 1
        p2 = len(num2) - 1
        res = []
        carry = 0

        while p1 >= 0 or p2 >= 0 or carry:
            d1 = int(num1[p1]) if p1 >= 0 else 0
            d2 = int(num2[p2]) if p2 >= 0 else 0

            current_sum = d1 + d2 + carry

            res.append(str(current_sum % 10))

            if current_sum > 9:
                carry = 1
            else:
                carry = 0
            
            p1 -= 1
            p2 -= 1
        
        res.reverse()

        return "".join(res)
        
            
"""
"19" "123"
  p1   p2

sum = 2
carry = 1

[2,4,1] -> [1,4,2] 
"142"

142
"""
        