class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda interval: interval[0])
        merged = []

        for interval in intervals:
            if not merged:
                merged.append(interval)
                continue
            if merged[-1][1] >= interval[0]:
                merged[-1][1] = max(interval[1],merged[-1][1])
            else:
                merged.append(interval)
        
        return merged

        # Time: O(nlogn), Space: O(n)

        