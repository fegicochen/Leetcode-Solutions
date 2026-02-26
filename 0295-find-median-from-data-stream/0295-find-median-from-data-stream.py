import heapq
class MedianFinder:
    """
    min_heap = [-1] everything bigger than max_heap
    max_heap = [-2] everything strictly smaller than min_heap
    [-1,-2,-3,-4,-5]

addnum:
    add to min heap
    pop min heap
    add to max heap

    if len max_heap == len min_heap + 2:
        pop max heap
        push min heap

find median
    case 1:   
        if len(min_heap) == len(max_heap):
            return pop both, add and / 2
    case 2:
        if len(max_heap) == len(min_heap) + 1:
            return top of max heap

    """
    def __init__(self):
        self.min_heap = []
        self.max_heap = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.min_heap, num)
        min_val = heapq.heappop(self.min_heap)
        heapq.heappush(self.max_heap, -min_val)

        if len(self.max_heap) == len(self.min_heap) + 2:
            max_val = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, max_val)
        
        # Time: O(log n)
  
    def findMedian(self) -> float:
        if len(self.min_heap) == len(self.max_heap):
            min_val = self.min_heap[0]
            max_val = -self.max_heap[0]
            median = (max_val + min_val)/2
            return median
        elif len(self.max_heap) == len(self.min_heap) + 1:
            return -self.max_heap[0]
        
        # Time: O(1)

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()