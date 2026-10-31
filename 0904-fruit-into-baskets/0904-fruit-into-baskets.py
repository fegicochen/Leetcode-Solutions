from collections import defaultdict

class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        count = defaultdict(int)
        l = 0
        best = 0

        for r in range(len(fruits)):
            count[fruits[r]] += 1

            while len(count) > 2:
                count[fruits[l]] -= 1
                if count[fruits[l]] == 0:
                    del count[fruits[l]]
                l += 1
        
            best = max(best, r - l + 1)

        return best
        # Time: O(n), Space: O(1)
            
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
        