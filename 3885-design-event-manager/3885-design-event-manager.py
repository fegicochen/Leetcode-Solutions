class EventManager:

    def __init__(self, events: list[list[int]]):
        self.event_to_priority = {event: priority for event, priority in events}
        self.max_heap = [(-priority, event) for event, priority in events]
        heapq.heapify(self.max_heap)

    def updatePriority(self, eventId: int, newPriority: int) -> None:
        self.event_to_priority[eventId] = newPriority
        heapq.heappush(self.max_heap, (-newPriority, eventId))

    def pollHighest(self) -> int:
        while self.max_heap and -self.max_heap[0][0] != self.event_to_priority.get(self.max_heap[0][1], -1):
            heapq.heappop(self.max_heap)
        
        if self.max_heap:
            _, e = heapq.heappop(self.max_heap)
            del self.event_to_priority[e]
            return e
        
        return -1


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