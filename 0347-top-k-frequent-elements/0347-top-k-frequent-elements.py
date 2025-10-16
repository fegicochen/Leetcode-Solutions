class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        sorted_items = sorted(count.items(), key=lambda x:x[1], reverse=True)
        res = []
        for i in range(k):
            res.append(sorted_items[i][0])
        return res

        # Time: O(n log n), Space: O(n)
            
"""
Input: nums = [1,1,1,2,2,3], k = 2
Output: [1,2]

counter = {1:3,2:2,3:1}
sorted_items = [(1,3),(2,2),(3,1)]
"""