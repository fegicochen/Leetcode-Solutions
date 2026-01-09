class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res, sol = [], []
        n = len(nums)

        def backtrack(i):
            if i == n:
                res.append(sol.copy())
                return

            
            sol.append(nums[i])
            backtrack(i + 1)
            sol.pop()

            while i + 1 < n and nums[i] == nums[i + 1]:
                i += 1
            backtrack(i + 1)
        
        backtrack(0)

        return res
        # Time: O(n * 2^n), Space: O(n)