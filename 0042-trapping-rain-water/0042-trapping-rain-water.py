class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        max_left = [0] * n
        max_right = [0] * n

        cur_max = 0
        for i, v in enumerate(height):
            max_left[i] = cur_max
            cur_max = max(v, cur_max)
        
        cur_max = 0
        for i in range(n - 1, -1, -1):
            v = height[i]
            max_right[i] = cur_max
            cur_max = max(v, cur_max)
        
        total_water = 0
        for i, h in enumerate(height):
            water = min(max_left[i], max_right[i]) - h
            if water > 0:
                total_water += water
        
        return total_water
        # Time: O(n), Space: O(n)