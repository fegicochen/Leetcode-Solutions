class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        l = 0
        r = m - 1

        row_in = -1

        while l <= r:
            mid = (l + r) // 2
            if matrix[mid][0] <= target:
                row_in = mid
                l = mid + 1
            else:
                r = mid - 1
        
        if row_in == -1:
            return False

        rl = 0
        rr = n - 1

        while rl <= rr:
            mid = (rl + rr) // 2
            if matrix[row_in][mid] == target:
                return True
            if matrix[row_in][mid] < target:
                rl = mid + 1
            else:
                rr = mid - 1
        
        return False

        # Time: O(log(m) + log(n)), Space: O(1)