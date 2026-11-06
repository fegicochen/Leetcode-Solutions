from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)

        # Space: O(n)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

        # Time: O(1)
        
    def get(self, key: str, timestamp: int) -> str:
        arr = self.store[key] # (timestamp, val)

        if not arr:
            return ''

        l, r = 0, len(arr) - 1
        last_occ = ''
        while l <= r:
            mid = (l+r) // 2
            if arr[mid][0] <= timestamp:
                last_occ = arr[mid][1]
                l = mid + 1
            else:
                r = mid - 1

        return last_occ

        # Time: O(log n)


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)

"""
{key: [(timestamp, value), (timestamp2, value2)]}
binary search for timestamp <= timestamp
"""