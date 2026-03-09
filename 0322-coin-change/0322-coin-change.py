class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def dfs(remaining_amount):
            if remaining_amount in memo:
                return memo[remaining_amount]

            if remaining_amount == 0:
                return 0
            
            if remaining_amount < 0:
                return float('inf')

            if remaining_amount > 0:
                least = float('inf')
                for c in coins:
                    res = 1 + dfs(remaining_amount - c)
                    least = min(res, least)
                memo[remaining_amount] = least
                return least

        res = dfs(amount)
        if res == float('inf'):
            return -1
        else:
            return res




        