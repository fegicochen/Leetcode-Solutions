from collections import deque
class MyStack:

    def __init__(self):
        self.queue = deque()
        
    def push(self, x: int) -> None:
        n = len(self.queue)
        self.queue.append(x)

        for _ in range(n):
            val = self.queue.popleft()
            self.queue.append(val)
        
    def pop(self) -> int:
        val = self.queue.popleft()
        return val
        

    def top(self) -> int:
        return self.queue[0]
        

    def empty(self) -> bool:
        if not self.queue:
            return True
        return False

        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()

"""
queue = [4,3,2,1]

push: push to end and popleft all in front of pushed element and append back in. O(n)

pop: popleft

top: queue[0]

empty: if queue



popleft
append
"""