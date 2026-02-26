class Solution:
    def containsNearbyAlmostDuplicate(self, nums: List[int], indexDiff: int, valueDiff: int) -> bool:
        if valueDiff < 0: return False
        
        buckets = {}
        width = valueDiff + 1 # Size of each bucket
        
        for i, v in enumerate(nums):
            # Figure out which bucket this value belongs in
            bucket_id = v // width
            
            # 1. Check if this bucket already has a number
            if bucket_id in buckets:
                return True
            
            # 2. Check the neighbor to the left
            if (bucket_id - 1) in buckets and abs(v - buckets[bucket_id - 1]) <= valueDiff:
                return True
                
            # 3. Check the neighbor to the right
            if (bucket_id + 1) in buckets and abs(v - buckets[bucket_id + 1]) <= valueDiff:
                return True
            
            # Add current value to its bucket
            buckets[bucket_id] = v
            
            # Maintain sliding window: remove the value that's too far away
            if i >= indexDiff:
                del buckets[nums[i - indexDiff] // width]
                
        return False