class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res, sol = [], [] # res = [[0,1],[1,0]], sol = []

        def backtrack():
            if len(sol) == len(nums):
                res.append(sol.copy())
                return
            
            for n in nums:
                if n not in sol:
                    sol.append(n)
                    backtrack()
                    sol.pop()

            return
        
        backtrack()
                    
        return res

"""
Input: 

                                
                                
                               1           2        3
                             12 13       21 23.   31 32
                            123 132     213 231   312 321
"""