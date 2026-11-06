class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_counts = defaultdict(int)
        prefix_counts[0] = 1

        res = 0
        curr = 0

        for n in nums:
            curr += n
            res += prefix_counts[curr - k]
            prefix_counts[curr] += 1
        
        return res

"""
nums = [1,2,3], k = 3
        1 3 6

brute force iterate thru every subarray
t: n^2 s: n

curr = 1 - 3 = -2
{0:1, }
res = 0



"""