class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        rev_d = digits
        rev_d.reverse()
        n = len(digits)

        i = 0
        while i < n:
            if rev_d[i] == 9:
                rev_d[i] = 0
                if i + 1 == n:
                    rev_d.append(1)
                    rev_d.reverse()
                    return rev_d
                i += 1
                continue
            rev_d[i] += 1
            rev_d.reverse()
            return rev_d
"""
digits = [0,1]
 i = 0
 n = 1

"""