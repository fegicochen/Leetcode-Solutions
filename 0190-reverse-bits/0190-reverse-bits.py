class Solution:
    def reverseBits(self, n: int) -> int:
        binary_n = bin(n)[2:].zfill(32)   # force 32 bits
        reversed_s = binary_n[::-1]
        return int(reversed_s, 2)
        