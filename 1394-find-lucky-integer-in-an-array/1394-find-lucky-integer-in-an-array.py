class Solution:
    def findLucky(self, arr: List[int]) -> int:
        best = -1
        count = Counter(arr)

        for k, v in count.items():
            if k == v:
                best = max(k, best)
        
        return best
        # Time: O(n), Space: O(n)