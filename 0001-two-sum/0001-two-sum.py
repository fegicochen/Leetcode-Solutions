class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for index, value in enumerate(nums):
            complement = target - value
            if complement in seen:
                return [index,seen[complement]]
            else:
                seen[value] = index

        # Time: O(n), Space: O(n)

        