class Solution:
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
        area_a = (ax2 - ax1) * (ay2 - ay1)
        area_b = (bx2 - bx1) * (by2 - by1)

        left = max(ax1, bx1)
        right = min(ax2, bx2)
        x_overlap = right - left

        top = min(ay2, by2)
        bottom = max(ay1, by1)
        y_overlap = top - bottom

        overlap = 0
        if x_overlap > 0 and y_overlap > 0:
            overlap = x_overlap * y_overlap

        return area_a + area_b - overlap
                



"""
area_a = (ax2 - ax1) * (ay2 - ay1) = (3+3) * (4) = 24
area_b = (bx2 - bx1) * (by2 - bx1) = 

overlap = 0
if (ax1 < bx1 < ax2) and (ay1 < by2 < ay2):
    x = ax2 - bx1 = 3
    y = by2 - ay1 = 2
    overlap = x * y

return area_a + area_b - overlap

"""
        