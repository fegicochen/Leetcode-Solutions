class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        nums.sort()
        median = nums[len(nums) // 2]

        moves = 0
        for n in nums:
            moves += abs(n - median)
        
        return moves


"""
1+2+9+10 = 22 / 4 = 5

nums = [1,10,2,9]
4 5 3 4 = 16

[1,2,3]
1+2+3 = 6/3 = 2


[1,0,0,8,6]

2 3 3 5 3 = 16

0 1 1 7 5 = 14


[1,2,3]

[1,2,9,10]
1 0 7 8 = 16
8 7 0 1 = 16 

"""