class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        n = len(heights)
        stk = []
        max_area = 0

        for i, height in enumerate(heights):
            start = i
            while stk and height < stk[-1][0]:
                h, j = stk.pop()
                w = i - j
                a = h * w
                max_area = max(max_area, a)
                start = j
            
            stk.append((height, start))
        
        while stk:
            h, j = stk.pop()
            w = n - j
            a = h * w
            max_area = max(max_area, a)
        
        return max_area
        # Time: O(n), Space: O(n)



"""
find every subarray and multiply width by minimum?
every subarray is O(n^2) and keep running minimum? too slow

"""   