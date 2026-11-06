class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def dfs(rem):
            if rem == 0:
                return 0
            if rem < 0:
                return float('inf')
            if rem in memo:
                return memo[rem]
            
            best = float('inf')
            for c in coins:
                res = dfs(rem - c)
                best = min(1 + res, best)
            
            memo[rem] = best
            return memo[rem]
        
        res = dfs(amount)
        return res if res != float('inf') else -1

"""
coins = [1,4,8,9], amount = 20
9911 = 4
884 = 3


"""
        





        