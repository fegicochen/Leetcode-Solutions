class NumArray:

    def __init__(self, nums: List[int]):
        self.prefix = []
        curr_sum = 0
        for n in nums:
            curr_sum += n
            self.prefix.append(curr_sum)
        # Time: O(n), Space: O(n)
        
    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right] - self.prefix[left - 1] if left != 0 else self.prefix[right]
        # Time: O(1), Space: O(1)        

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)