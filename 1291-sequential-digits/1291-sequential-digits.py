class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        res = []
        sample = "123456789"
        
        min_len = len(str(low))
        max_len = len(str(high))

        for length in range(min_len, max_len + 1):
            for start in range(10 - length):
                num = int(sample[start : start + length])

                if low <= num <= high:
                    res.append(num)

        return res
        # Time: O(1), Space: O(1)


"""
low = 100
123
234
high = 300

length  = 3
start = 1
"""
        