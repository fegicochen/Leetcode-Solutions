class EventManager:

    def __init__(self, events: list[list[int]]):

        self.priorities = defaultdict(lambda:0, events)

        self.heap = [(-priority, indx) for indx, priority in events]
        heapify(self.heap)

        return


    def updatePriority(self, eventId: int, newPriority: int) -> None:

        self.priorities[eventId] = newPriority
        heappush(self.heap, (-newPriority, eventId))

        return


    def pollHighest(self) -> int:

        while self.heap:
            priority,indx = heappop(self.heap)

            if self.priorities[indx] == -priority:
                del self.priorities[indx]
                return indx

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