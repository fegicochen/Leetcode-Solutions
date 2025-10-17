class Solution:
    def maxArea(self, height: List[int]) -> int:
        best = 0
        l, r = 0, len(height) - 1
        while l < r:
            length = min(height[l], height[r])
            width = r - l
            area = length * width
            best = max(best,area)
            if height[l] <= height[r]:
                l += 1
            else:
                r -= 1
        return best

        # Time: O(n), Space: O(1)






"""
Input: height = [1,8,6,2,5,4,8,3,7]
                   l
                                 r
Output: 49
length = 7
width = 7

"""
        