class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        count = {}
        left = {}
        right = {}
        for i, n in enumerate(nums):
            if n not in count:
                count[n] = 1
                left[n] = i
                right[n] = i
            else:
                count[n] += 1
                right[n] = i
        degree = max(count.values())

        shortest = float('inf')
        for k, v in count.items():
            if v == degree:
                d = right[k] - left[k] + 1
                shortest = min(shortest, d)
        return shortest

        # Time: O(n), Space: O(n)

                    
                





        