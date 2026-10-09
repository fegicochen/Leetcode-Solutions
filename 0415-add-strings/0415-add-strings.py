class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        p1 = len(num1) - 1
        p2 = len(num2) - 1
        res = []
        sum = 0
        carry = False

        while p1 >= 0 and p2 >= 0:
            d1 = int(num1[p1])
            d2 = int(num2[p2])

            sum = d1 + d2 + 1 if carry else d1 + d2

            res.append(str(sum % 10))

            if sum > 9:
                carry = True
            else:
                carry = False
            
            p1 -= 1
            p2 -= 1
        
        while p1 >= 0:
            sum = int(num1[p1]) + 1 if carry else int(num1[p1])
            res.append(str(sum % 10))
            if sum > 9:
                carry = True
            else:
                carry = False
            
            p1 -= 1

        while p2 >= 0:
            sum = int(num2[p2]) + 1 if carry else int(num2[p2])
            res.append(str(sum % 10))
            if sum > 9:
                carry = True
            else:
                carry = False
            
            p2 -= 1
        
        if carry:
            res.append('1')
        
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
        