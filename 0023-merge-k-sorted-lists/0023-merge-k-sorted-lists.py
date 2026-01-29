# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        pointers = lists
        min_heap = []
        dummy = ListNode()
        head = dummy
        n = len(lists)
        for k in range(len(pointers)):
            if pointers[k] != None:
                value = pointers[k].val
                pointer = pointers[k]
                heapq.heappush(min_heap, (value, id(pointer), pointers[k]))
        while len(min_heap):
            if len(min_heap) == 0:
                break
            min_val, unique_id, pointer = heapq.heappop(min_heap)
            pointer = pointer.next
            head.next = ListNode(min_val)
            head = head.next
            if pointer != None:
                heapq.heappush(min_heap, (pointer.val, id(pointer), pointer))

        return dummy.next
     