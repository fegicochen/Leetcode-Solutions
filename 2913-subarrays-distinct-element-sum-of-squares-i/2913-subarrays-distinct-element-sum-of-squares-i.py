class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        
        # Segment tree arrays (1-indexed for tree structure)
        sum_val = [0] * (4 * n)
        sum_sq = [0] * (4 * n)
        lazy = [0] * (4 * n)
        
        def push_down(node, start, end):
            if lazy[node] != 0:
                mid = (start + end) // 2
                left_len = mid - start + 1
                right_len = end - mid
                v = lazy[node]
                
                # Update left child
                sum_sq[node * 2] = (sum_sq[node * 2] + 2 * v * sum_val[node * 2] + v * v * left_len) % MOD
                sum_val[node * 2] = (sum_val[node * 2] + v * left_len) % MOD
                lazy[node * 2] = (lazy[node * 2] + v) % MOD
                
                # Update right child
                sum_sq[node * 2 + 1] = (sum_sq[node * 2 + 1] + 2 * v * sum_val[node * 2 + 1] + v * v * right_len) % MOD
                sum_val[node * 2 + 1] = (sum_val[node * 2 + 1] + v * right_len) % MOD
                lazy[node * 2 + 1] = (lazy[node * 2 + 1] + v) % MOD
                
                lazy[node] = 0
        
        def update(node, start, end, l, r, val):
            if l <= start and end <= r:
                length = end - start + 1
                # The core math trick: (x + v)^2 = x^2 + 2vx + v^2
                sum_sq[node] = (sum_sq[node] + 2 * val * sum_val[node] + val * val * length) % MOD
                sum_val[node] = (sum_val[node] + val * length) % MOD
                lazy[node] = (lazy[node] + val) % MOD
                return
            
            push_down(node, start, end)
            mid = (start + end) // 2
            
            if l <= mid:
                update(node * 2, start, mid, l, r, val)
            if r > mid:
                update(node * 2 + 1, mid + 1, end, l, r, val)
                
            sum_val[node] = (sum_val[node * 2] + sum_val[node * 2 + 1]) % MOD
            sum_sq[node] = (sum_sq[node * 2] + sum_sq[node * 2 + 1]) % MOD

        total_sum = 0
        last_seen = {}
        
        for i in range(n):
            # Find the range of start indices where adding nums[i] increases the distinct count
            l = last_seen.get(nums[i], -1) + 1
            r = i
            
            # Increment the distinct count for all subarrays starting in [l, r] and ending at i
            update(1, 0, n - 1, l, r, 1)
            
            # The root of the segment tree (node 1) now holds the sum of squares 
            # for ALL valid subarrays ending at the current index i
            total_sum = (total_sum + sum_sq[1]) % MOD
            
            # Update the last seen index for the current number
            last_seen[nums[i]] = i
            
        return total_sum
                