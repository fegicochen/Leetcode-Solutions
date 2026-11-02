class EventManager:

    def __init__(self, events: list[list[int]]):
        self.events = events
        self.eventMap = {eid:priority for eid,priority in events} #store eid:priority
        self.heap = [(-priority,eid) for eid,priority in events]
        heapq.heapify(self.heap)
        
    def updatePriority(self, eventId: int, newPriority: int) -> None:
        if eventId not in self.eventMap:
            return
        heapq.heappush(self.heap,(-newPriority,eventId))
        self.eventMap[eventId] = newPriority

    def pollHighest(self) -> int:
        while self.heap:
            heap_p,heap_eid = heapq.heappop(self.heap)
            if heap_eid not in self.eventMap or self.eventMap[heap_eid] != -heap_p:
                continue #stale
            else:
                del self.eventMap[heap_eid]
                return heap_eid
        return -1

# Your EventManager object will be instantiated and called as such:
# obj = EventManager(events)
# obj.updatePriority(eventId,newPriority)
# param_2 = obj.pollHighest()