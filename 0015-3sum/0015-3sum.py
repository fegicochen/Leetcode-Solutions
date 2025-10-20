class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        n = len(nums)

        for i in range(n - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            if nums[i] + nums[i+1] + nums[i+2] > 0: break
            if nums[i] + nums[-2] + nums[-1] < 0:   continue
            l = i + 1
            h = n - 1
            target = -nums[i]
            while l < h:
                s = nums[l] + nums[h]
                if s == target:
                    res.append([nums[i],nums[l],nums[h]])
                    l += 1
                    h -= 1
                    while l < h and nums[l] == nums[l - 1]:
                        l += 1
                    while l < h and nums[h] == nums[h + 1]:
                        h -= 1
                elif s < target:
                    l += 1
                else:
                    h -= 1
        return res

        # Time: O(n^2), Space: O(1)





"""
Input: nums = [-4,-1,-1,0,1,2]
             i 
                   l
                            h 
target = 4
s = 1
1 < 4

Output: [[-1,-1,2],[-1,0,1]]




"""
        