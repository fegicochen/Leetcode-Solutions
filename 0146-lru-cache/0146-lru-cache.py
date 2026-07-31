class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:


    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} # Map key -> node

        # beginning and ends of doubly linked list
        self.head = Node(-1,-1)
        self.tail = Node(-1,-1)

        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        existing_node = self.cache[key]
        new_node = Node(key, existing_node.val)
        self.insert_node(new_node)
        self.remove_node(existing_node)
        self.cache[key] = new_node
        return new_node.val
        # O(1)
        

    def put(self, key: int, value: int) -> None:
        # remove node if key exists
        if key in self.cache:
            found = self.cache[key]
            self.remove_node(found)

        # insert node to end
        node = Node(key, value)
        self.insert_node(node)
        self.cache[key] = node
        
        if len(self.cache) > self.capacity:
            first = self.head.next
            first_key = first.key
            del self.cache[first_key]
            self.remove_node(first)
        # O(1)
    
    def insert_node(self, node):
        prev = self.tail.prev
        prev.next = node
        node.prev = prev
        node.next = self.tail
        self.tail.prev = node
        # O(1)
    
    def remove_node(self, node):
        prev = node.prev
        next = node.next
        prev.next = next
        next.prev = prev
        # O(1)




        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)

"""
{ 2:pointer2,1:pointer1,3:3}

2->1->3

"""