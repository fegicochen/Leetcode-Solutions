class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        max1 = max2 = max3 = float('-inf')
        min1 = min2 = float('inf')
        
        for n in nums:
            # Update the 3 largest elements
            if n > max1:
                max3 = max2
                max2 = max1
                max1 = n
            elif n > max2:
                max3 = max2
                max2 = n
            elif n > max3:
                max3 = n
                
            # Update the 2 smallest elements
            if n < min1:
                min2 = min1
                min1 = n
            elif n < min2:
                min2 = n
                
        # The max product is either the top 3 maxes OR the 2 lowest mins * the top max
        return max(max1 * max2 * max3, min1 * min2 * max1)

"""
[-6,-5,-3,-1,1]
neg = [-6,-5,-3,-1]
pos = [1]
-15
"""
        