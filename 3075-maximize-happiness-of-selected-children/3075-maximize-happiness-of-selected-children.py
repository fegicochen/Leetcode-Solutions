class Solution:
    def maximumHappinessSum(self, happiness: List[int], k: int) -> int:
        happiness.sort(reverse=True)  # O(n log n)
        total = 0
        for i in range(k):
            total += max(0, happiness[i] - i)
        return total
        # Time: O(n log n), Space: O(1)
        