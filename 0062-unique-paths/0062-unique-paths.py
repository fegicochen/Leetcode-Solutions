class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1

        for r in range(m):
            for c in range(n):
                if r == 0 and c == 0:
                    continue
                left = dp[r][c-1] if c > 0 else 0
                above = dp[r-1][c] if r > 0 else 0
                dp[r][c] = left+above
        
        return dp[-1][-1]
        # Time: O(m * n), Space: O(m * n)