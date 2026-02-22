# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        if not headA or not headB:
            return None
        
        def get_length(node):
            length = 0
            while node:
                length += 1
                node = node.next
            return length

        lenA, lenB = get_length(headA), get_length(headB)
        
        currA, currB = headA, headB
        if lenA < lenB:
            for i in range(lenB - lenA):
                currB = currB.next
        elif lenB < lenA:
            for i in range(lenA - lenB):
                currA = currA.next
        
        while currA != currB:
            currA = currA.next
            currB = currB.next
        
        return currA

        # Time: O(m + n), Space: O(1)



"""
Input: intersectVal = 2, listA = [1,9,1,2,4], listB = [3,2,4], skipA = 3, skipB = 1
Output: Intersected at '2'

"""

        