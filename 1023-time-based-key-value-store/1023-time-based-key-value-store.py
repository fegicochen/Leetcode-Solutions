class TimeMap:

    def __init__(self):
        self.m = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.m:
            self.m[key] = []

        self.m[key].append((timestamp,value))
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.m:
            return ""

        n = len(self.m[key])
        l = 0
        r = n - 1
        tuples = self.m[key]
        ans = ""

        while l <= r:
            mid = (l+r)//2
            if tuples[mid][0] <= timestamp:
                ans = tuples[mid][1]
                l = mid + 1
            else:
                r = mid - 1
        return ans


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)