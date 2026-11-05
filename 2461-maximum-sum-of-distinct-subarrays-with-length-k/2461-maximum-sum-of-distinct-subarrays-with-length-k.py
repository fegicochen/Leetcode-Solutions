class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        seen = set()
        best = 0
        l = 0
        window_sum = 0

        for r in range(len(nums)):
            while (r - l + 1) > k or nums[r] in seen:
                seen.remove(nums[l])
                window_sum -= nums[l]
                l += 1
            
            seen.add(nums[r])
            window_sum += nums[r]

            if (r - l + 1) == k:
                best = max(best, window_sum)
        
        return best
        # T: O(n), Space: O(k)


"""
nums = [1,5,4,2,9,9,9], k = 3
                  l
                    r

seen = {9}
best = 15
    
while (r - l + 1) > 3 or nums[r] in seen:
    seen.remove(nums[l])
    l += 1

seen.add(nums[r])

if (r - l + 1) == 3:
    best = max(best, sum(seen))
"""
        