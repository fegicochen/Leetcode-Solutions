class MyQueue:

    def __init__(self):
        self.queue = []
        self.stack = []
        

    def push(self, x: int) -> None:
        if not self.queue:
            self.queue.append(x)
        else:
            self.stack.append(x)

    def pop(self) -> int:
        if self.queue:
            top = self.queue.pop()
        if not self.queue:
            n = len(self.stack) - 1
            while n >= 0:
                popped = self.stack.pop()
                self.queue.append(popped)
                n -= 1
        return top
    def peek(self) -> int:
        top = self.queue[-1]
        return top
        
    def empty(self) -> bool:
        if not self.queue:
            return True
        else:
            return False
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()