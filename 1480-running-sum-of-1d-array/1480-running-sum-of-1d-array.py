class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        r_s = []
        n = len(nums)

        for i in range(n):
            if i == 0:
                r_s.append(nums[i])
            else:
                r_s.append(nums[i] + r_s[i-1])
        
        return r_s

        # Time: O(n), Space: O(n)


        