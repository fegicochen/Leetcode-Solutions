class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        lowest = float('inf')

        for p in prices:
            if p < lowest:
                lowest = p
            max_profit = max(max_profit, p - lowest)
        
        return max_profit
        
        # Time: O(n), Space: O(1)
        