# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        seen = set()

        curA = headA
        while curA:
            seen.add(curA)
            curA = curA.next

        curB = headB
        while curB:
            if curB in seen:
                return curB
            curB = curB.next

        return None
        # Time: O(m + n), Space: O(n)



"""
Input: intersectVal = 2, listA = [1,9,1,2,4], listB = [3,2,4], skipA = 3, skipB = 1
Output: Intersected at '2'

"""

        