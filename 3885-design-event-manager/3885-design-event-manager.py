import heapq
class EventManager:
    def __init__(self, events: list[list[int]]):
        self.id_to_priority = dict()
        self.max_heap = []

        for e_id, priority in events:
            self.id_to_priority[e_id] = priority
            self.max_heap.append((-priority, e_id))
        
        heapq.heapify(self.max_heap)
        # Time: O(nlogk), Space: O(n)
             
    def updatePriority(self, eventId: int, newPriority: int) -> None:
        self.id_to_priority[eventId] = newPriority
        heapq.heappush(self.max_heap, (-newPriority, eventId))
        # T: O(logk)

    def pollHighest(self) -> int:
        while True:
            if not self.max_heap:
                return -1

            neg_priority, e_id = heapq.heappop(self.max_heap)

            if e_id not in self.id_to_priority or self.id_to_priority[e_id] != -neg_priority:
                continue
            else:
                del self.id_to_priority[e_id]
                return e_id
        # T: O(nlogk)


"""
[[[18,1],[9,1],[5,6],[14,4],[10,5],[6,3]]] 

heap = [[5,6], [10,5], [14,4], [6,3], [9,1], [18,1]]

dict = {18:9, 5:6}

-6, 5


"""

# Your EventManager object will be instantiated and called as such:
# obj = EventManager(events)
# obj.updatePriority(eventId,newPriority)
# param_2 = obj.pollHighest()