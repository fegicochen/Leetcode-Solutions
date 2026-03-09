class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for a in range(1, amount + 1):
            least = float('inf')
            for c in coins:
                remaining = a - c
                if remaining < 0:
                    continue
                res = 1 + dp[remaining]
                least = min(res, least)
            dp[a] = least

        return dp[amount] if dp[amount] != float('inf') else -1