class Solution:
    def isRectangleOverlap(self, rec1: List[int], rec2: List[int]) -> bool:
        x1, y1, x2, y2 = rec1
        x3, y3, x4, y4 = rec2

        # check if r2 is to right or left or above or below
        if x3 >= x2 or x1 >= x4 or y1 >= y4 or y3 >= y2:
            return False
        
        return True
        # Time: O(1), Space: O(1)
        