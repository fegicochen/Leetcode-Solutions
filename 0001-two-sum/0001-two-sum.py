class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_to_index = {}
        for i, n in enumerate(nums):
            complement = target - n
            if complement in num_to_index:
                return [i,num_to_index[complement]]
            else:
                num_to_index[n] = i
    
    # Time: O(n), Space: O(n)

        