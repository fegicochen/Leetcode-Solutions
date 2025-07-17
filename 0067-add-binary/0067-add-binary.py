class Solution:
    def addBinary(self, a: str, b: str) -> str:
        a_p = len(a) - 1
        b_p = len(b) - 1
        carry = False
        added = []
        while a_p >= 0 or b_p >= 0 or carry:
            bit_a = a[a_p] if a_p >= 0 else '0'
            bit_b = b[b_p] if b_p >= 0 else '0'

            total = int(bit_a) + int(bit_b) + (1 if carry else 0)
            if total >= 2:
                carry = True
            else:
                carry = False
            added.append(str(total%2))
            a_p, b_p = a_p - 1, b_p - 1
        return ''.join(reversed(added))
            



        