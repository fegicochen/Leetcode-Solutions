"""
addNum:
add num
sort arr

[2,3,4,5]
 l     r
find median:
 0, 2    0+2/2 = 1
 0, 3     0+3/2 = 1

 if 3(r) mod 2 == 1:
    0+3/2 = 1, arr[1]
    1 + 1 = 2, arr[2]
    return low_med + high_med/2 


"""

class MedianFinder:

    def __init__(self):
        self.arr = []
        
    def addNum(self, num: int) -> None:
        self.arr.append(num)
        self.arr.sort()
    
    # Time: O(n log n)

    def findMedian(self) -> float:
        l, r = 0, len(self.arr) - 1
        if r % 2 == 1:
            low_idx = (l + r) // 2
            hi_idx = (l + r) // 2 + 1
            return (self.arr[low_idx] + self.arr[hi_idx]) / 2
        else:
            median_idx = (l + r) // 2
            return self.arr[median_idx]
    # Time: O(1)

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()