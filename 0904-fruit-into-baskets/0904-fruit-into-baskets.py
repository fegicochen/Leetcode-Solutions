from collections import defaultdict

class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        count = defaultdict(int)
        l, r = 0, 0
        best = 0

        while r < len(fruits):
            fruit = fruits[r]
            width = r - l + 1
            if len(count) < 2:
                count[fruit] += 1
                best = max(best, width)
                r += 1
            elif fruit in count:
                count[fruit] += 1
                best = max(best, width)
                r += 1
            else:
                fruit_l = fruits[l]
                count[fruit_l] -= 1
                if count[fruit_l] == 0:
                    del count[fruit_l]
                l += 1
        
        return best
        # Time: O(n), Space: O(n)
            
"""
sliding window:
    - max 2 types
    - once reach diff we remove from left pointer until only have one type
    - then resume moving right pointer
    - track max amt of fruits at every addition
    - return max amt


fruits = [1,2,3,2,2]
            l
              r

          
          2 : 1

          r - l + 1
          max_amt = 2

if len(count) < 2

elif r in count go
check width
r += 1

else count[l] -= 1 if 0 then del

"""
        