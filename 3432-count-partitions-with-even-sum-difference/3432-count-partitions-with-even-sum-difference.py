class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        n = len(nums)
        even = 0

        for i in range(n - 1):
            left = nums[:i+1]
            right = nums[i+1:]
            left_sum = sum(left)
            right_sum = sum(right)
            if (left_sum - right_sum) % 2 == 0:
                even += 1
        
        return even

    # Time: O(n^2), Space: O(n)
