class MyHashSet:

    def __init__(self):
        self.set = [[] for i in range(10001)]

    def add(self, key: int) -> None:
        hashed = key % 10**4
        bucket = self.set[hashed]
        if key not in bucket:
            self.set[hashed].append(key)
        
    def remove(self, key: int) -> None:
        hashed = key % 10**4
        bucket = self.set[hashed]
        if key in bucket:
            self.set[hashed].remove(key)
        
    def contains(self, key: int) -> bool:
        hashed = key % 10**4
        bucket = self.set[hashed]
        if key in bucket:
            return True
        else:
            return False
        
# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)