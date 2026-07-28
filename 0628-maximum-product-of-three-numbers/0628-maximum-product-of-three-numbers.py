class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        if len(nums) == 3:
            return nums[0] * nums[1] * nums[2]

        pos = []
        neg = []
        for n in nums:
            if n >= 0:
                pos.append(n)
            else:
                neg.append(n)
        
        neg.sort()
        pos.sort()
        neg_way = float('-inf')
        pos_way = float('-inf')
        all_neg = float('-inf')

        if len(neg) >= 2 and len(pos) >= 1:
            neg_way = neg[0] * neg[1] * pos[-1]

        if len(pos) >= 3:
            pos_way = pos[-1] * pos[-2] * pos[-3]
        
        if len(neg) >= 3:
            all_neg = neg[-1] * neg[-2] * neg[-3]
        
        return max(neg_way, pos_way, all_neg)
        # Time: O(n log n), Space: O(n)

"""
[-6,-5,-3,-1,1]
neg = [-6,-5,-3,-1]
pos = [1]
-15
"""
        