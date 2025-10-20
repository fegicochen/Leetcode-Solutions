class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = set()        # store canonical (a<=b<=c) tuples
        used_i = set()     # skip duplicate anchors

        for i in range(n):
            a = nums[i]
            if a in used_i:
                continue
            used_i.add(a)

            need = -a
            seen = set()       # values we've seen for this i
            used_pair = set()  # prevents adding same pair for this i

            for j in range(i + 1, n):
                b = nums[j]
                c = need - b
                if c in seen:
                    # canonicalize to avoid dup triplets across different i/j orders
                    trip = tuple(sorted((a, b, c)))
                    if trip not in res and (min(b, c), max(b, c)) not in used_pair:
                        res.add(trip)
                        used_pair.add((min(b, c), max(b, c)))
                seen.add(b)

        return [list(t) for t in res]

"""
Input: nums = [-1,0,1,2,-1,-4]
                i j
Output: [[-1,-1,2],[-1,0,1]]

{-1: (0,1)}
1
0 - 1


"""
        