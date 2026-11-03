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
            
        min_x, max_y = float('inf'), float('-inf')
        max_x, min_y = float('-inf'), float('inf')
        # top boundary
        l = 0
        r = x

        while l < r:
            m = (l + r) // 2
            if rowContainsOne(m):
                r = m
            else:
                l = m + 1

        min_x = l

        # bottom boundary
        l = x
        r = len(image) - 1

        while l < r:
            m = (l + r + 1) // 2
            if rowContainsOne(m):
                l = m
            else:
                r = m - 1

        max_x = l

        # left boundary
        l = 0
        r = y

        while l < r:
            m = (l + r) // 2
            if colContainsOne(m):
                r = m
            else:
                l = m + 1

        min_y = l

        # right boundary
        l = y
        r = len(image[0]) - 1

        while l < r:
            m = (l + r + 1) // 2
            if colContainsOne(m):
                l = m
            else:
                r = m - 1

        max_y = l

        return (max_y - min_y + 1) * (max_x - min_x + 1)

        





"""
x = 0, y = 2

x = 2, y = 1


y - y + 1 = 2
x - x + 1 = 3


# top boundary
l = 0, r = x

while l < r:
    m = (l + r) // 2
    if rowContainsOne(m):
        r = m
    else:
        l = m + 1

min_x = l

# bottom boundary
l = x, r = len(image) - 1

while l < r:
    m = (l + r + 1) // 2
    if rowContainsOne(m):
        l = m
    else:
        r = m - 1

max_x = l

# left boundary
l = 0, r = y

while l < r:
    m = (l + r) // 2
    if colContainsOne(m):
        r = m
    else:
        l = m + 1

min_y = l

# right boundary
l = y, r = len(image[0]) - 1

while l < r:
    m = (l + r + 1) // 2
    if colContainsOne(m):
        l = m
    else:
        r = m - 1

max_y = l



"""
        