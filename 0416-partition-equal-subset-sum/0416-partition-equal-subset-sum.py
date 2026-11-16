class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2 == 1:
            return False
        target = total // 2

        possible_sums = {0}
        for n in nums:
            new_sums = set()

            for s in possible_sums:
                new_sum = s + n
                new_sums.add(s)

                if new_sum == target:
                    return True
                
                if new_sum < target:
                    new_sums.add(new_sum)
            
            possible_sums = new_sums
        
        return False



"""
nums = [1,5,11,5]
22
11

1+2+3+5 = 11
5.5?

nums = [1,5,11,5]
dp = [1,6,11]
"""
        