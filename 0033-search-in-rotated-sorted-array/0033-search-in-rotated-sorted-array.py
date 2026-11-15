class Solution:
    def search(self, nums: list[int], target: int) -> int:
        if not nums:
            return -1

        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2

            if nums[mid] == target:
                return mid
            
            elif nums[l] <= nums[mid]: # l side is sorted
                if nums[l] <= target < nums[mid]: # target is on l side so shrink r pointer
                    r = mid - 1
                else: # target is on r side so shrink l pointer
                    l = mid + 1
            
            else: # r side is sorted
                if nums[mid] < target <= nums[r]: # target is on r side
                    l = mid + 1
                else: # target is on l side
                    r = mid - 1
        
        return -1 # couldnt find
        # Time: O(log n), Space: O(1)
                

"""
Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4
        

        if mid == target:
            return index
        
        elif left side sorted (l <= mid):
            if target in left side:
                r = mid - 1
            else target is in r side:
                l = mid + 1

        else r side is sorted:
            if target in r side:
                l = mid + 1
            else target is in l side:
                r = mid - 1
"""
        