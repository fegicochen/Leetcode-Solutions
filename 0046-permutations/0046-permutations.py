class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, sol = [], []
        N = len(nums)

        def backtrack(remaining):
            if len(sol) == N:
                res.append(sol.copy())
                return

            # iterate over indices
            for i in range(len(remaining)):
                x = remaining[i]
                sol.append(x)

                next_remaining = remaining[:i] + remaining[i + 1:]
                backtrack(next_remaining)

                sol.pop()
        
        backtrack(nums)
        
        return res


        