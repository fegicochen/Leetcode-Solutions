class Solution:
    def minArea(self, image: list[list[str]], x: int, y: int) -> int:
        def rowContainsOne(row):
            for num in image[row]:
                if num == '1':
                    return True
            return False
        
        def colContainsOne(col):
            for r in range(len(image)):
                num = image[r][col]
                if num == '1':
                    return True
            return False

        # top boundary
        l = 0
        r = x
        first_occ = -1

        while l <= r:
            m = (l + r) // 2
            if rowContainsOne(m):
                first_occ = m
                r = m - 1
            else:
                l = m + 1

        min_x = first_occ

        # bottom boundary
        l = x
        r = len(image) - 1
        last_occ = -1

        while l <= r:
            m = (l + r) // 2
            if rowContainsOne(m):
                last_occ = m
                l = m + 1
            else:
                r = m - 1

        max_x = last_occ

        # left boundary
        l = 0
        r = y
        first_occ = -1

        while l <= r:
            m = (l + r) // 2
            if colContainsOne(m):
                first_occ = m
                r = m - 1
            else:
                l = m + 1

        min_y = first_occ

        # right boundary
        l = y
        r = len(image[0]) - 1
        last_occ = -1

        while l <= r:
            m = (l + r) // 2
            if colContainsOne(m):
                last_occ = m
                l = m + 1
            else:
                r = m - 1

        max_y = last_occ

        return (max_y - min_y + 1) * (max_x - min_x + 1)
        # Time: O(N * logM + M * logN), Space: O(1)