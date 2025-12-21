class Solution:
    def hammingWeight(self, n: int) -> int:
        binary_string = bin(n) # '0b101010'
        bits = binary_string[2:]    # '101010'
        count = 0
        for n in bits:
            if n == '1':
                count += 1
        return count

    # Time: O(b), Space: O(b)