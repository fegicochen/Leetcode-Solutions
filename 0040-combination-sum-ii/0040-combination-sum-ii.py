class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        nums = sorted(candidates)
        n = len(nums)
        res, sol = [], []

        def backtrack(i, cur_sum):
            if cur_sum == target:
                res.append(sol.copy())
                return
            
            if i == n:
                return

            if cur_sum + nums[i] > target:
                return
            
            # include nums[i]
            sol.append(nums[i])
            backtrack(i + 1, cur_sum + nums[i])
            sol.pop()
            
            # exclude nums[i] and skip duplicates
            while i + 1 < n and nums[i] == nums[i + 1]:
                i += 1
            backtrack(i + 1, cur_sum)

        backtrack(0, 0)
        return res
        # Time: O(), Space: O()