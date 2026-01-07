class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res, sol = [], []
        nums = candidates
        nums.sort()
        n = len(nums)

        def backtrack(i, cur_sum):
            if cur_sum == target:
                res.append(sol.copy())
                return
            
            if i == n or cur_sum > target:
                return
                
            sol.append(nums[i])
            backtrack(i + 1, cur_sum + nums[i])
            sol.pop()
            
            while (i + 1) < n and nums[i] == nums[i + 1]:
                i += 1
            backtrack(i + 1, cur_sum)

        
        backtrack(0, 0)

        return res
