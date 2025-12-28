# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)

        curr = dummy
        for _ in range(n + 1):
            curr = curr.next
        
        prev = dummy
        while curr:
            curr = curr.next
            prev = prev.next
        
        remove = prev.next
        prev.next = remove.next

        return dummy.next
        # Time: O(n), Space: O(1)
