"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = Node(0, head, None)
        curr = dummy
        copy = Node(0, None, None)
        copy_curr = copy
        m = {}
        
        while curr.next:
            new_node = Node(curr.next.val, None, None)
            m[curr.next] = new_node
            copy_curr.next = new_node
            curr = curr.next
            copy_curr = copy_curr.next

        orig_curr = dummy
        random_curr = copy

        while orig_curr:
            if orig_curr.random:
                random_curr.random = m[orig_curr.random]
            orig_curr = orig_curr.next
            random_curr = random_curr.next
        
        return copy.next
        # Time: O(n), Space: O(n)