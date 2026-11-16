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
        # Time: O(n * target), Space: O(target)