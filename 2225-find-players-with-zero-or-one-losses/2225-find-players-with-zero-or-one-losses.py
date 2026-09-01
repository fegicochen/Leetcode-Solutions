"""
questions:
no duplicates? none
is there always an answer? not for each array
increasing order only? nope, need to sort
can matches be empty? at least one
is matches always valid input? yes
can winner and loser be same in matches? no

approach 1:
count losses of each player using hashmap, add to zero and one losses arrays and sort 
approach 2:
make array of 10^5 + 1 indices. count losses and go over array and add to zero and one losses arrays
-1 init, 0 if won any, positive for losses
"""
from collections import defaultdict
class Solution:
    def findWinners(self, matches: List[List[int]]) -> List[List[int]]:
        losses = [-1] * 100001
        # O(1) space
        
        for w, l in matches:
            if losses[w] == -1:
                losses[w] = 0

            losses[l] = max(losses[l] + 1, 1)
        # O(n) time
        
        zero_losses = []
        one_loss = []

        for i, l in enumerate(losses):
            if l == 0:
                zero_losses.append(i)
            elif l == 1:
                one_loss.append(i)
        # O(1) time

        return [zero_losses, one_loss]
        # Time: O(n), Space: O(1)