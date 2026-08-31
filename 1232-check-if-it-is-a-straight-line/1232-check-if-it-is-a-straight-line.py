class Solution:
    def checkStraightLine(self, coordinates: List[List[int]]) -> bool:
        if len(coordinates) == 2:
            return True
        
        x1, y1 = coordinates[0]
        x2, y2 = coordinates[1]

        if x2 != x1:
            slope = (y2 - y1) / (x2 - x1)
        else:
            slope = 'inf'

        for i in range(2, len(coordinates)):
            x, y = coordinates[i]
            if x != x1:
                curr_slope = (y - y1) / (x - x1)
            else:
                curr_slope = 'inf'
            if curr_slope != slope:
                return False

        return True
        # Time: O(n), Space: O(1)