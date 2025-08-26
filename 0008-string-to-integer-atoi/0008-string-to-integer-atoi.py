class Solution:
    def myAtoi(self, s: str) -> int:
        i = 0
        n = len(s)
        sign = 1
        numl = []

        while i < n and s[i] == ' ':
            i += 1
        
        if i < n and s[i] == '-':
            sign = -1
            i += 1
        elif i < n and s[i] == '+':
            i += 1
        
        if i < n and s[i].isdigit():
            while i < n and s[i] == '0':
                i += 1
            while i < n and s[i].isdigit():
                numl.append(s[i])
                i += 1
            string_num = "".join(numl)
            if len(string_num) != 0:
                num = int(string_num) * sign
                if num > (2**31 - 1):
                    return 2**31 - 1
                elif num < -(2**31):
                    return -(2**31)
                else:
                    return num
            else:
                return 0
        else:
            return 0
        
        # Time: O(n), Space: O(n)