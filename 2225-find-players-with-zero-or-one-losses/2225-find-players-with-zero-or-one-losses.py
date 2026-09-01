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
        players = set()
        for w, l in matches:
            if w not in players:
                players.add(w)
            if l not in players:
                players.add(l)
        
        losses = defaultdict(int)
        for w, l in matches:
            losses[l] += 1
        
        zero_losses = []
        one_loss = []

        for p in players:
            if p in losses:
                if losses[p] == 1:
                    one_loss.append(p)
            else:
                zero_losses.append(p)

        zero_losses.sort()
        one_loss.sort()
        return [zero_losses, one_loss]
        # Time: O(n log n), Space: O(n)