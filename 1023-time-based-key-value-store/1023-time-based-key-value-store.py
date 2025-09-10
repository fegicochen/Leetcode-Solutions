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

        while l <= r:
            mid = (l+r)//2
            if tuples[mid][0] == timestamp:
                return tuples[mid][1]
            elif tuples[mid][0] < timestamp:
                l = mid + 1
            else:
                r = mid - 1
        if r < 0:
            return ""
        return tuples[r][1]


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)