# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # length = 0
        # curr = head
        # middle = head
        # while curr:
        #     curr = curr.next
        #     length += 1
        # moves = length // 2
        # while moves > 0:
        #     middle = middle.next
        #     moves -= 1
        # return middle
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

        # Time: O(n), Space: O(1)


        