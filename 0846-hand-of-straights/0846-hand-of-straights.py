class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False
        
        count = Counter(hand)

        for card in sorted(count.keys()):
            if card not in count:
                continue

            straights = count[card]
            del count[card]

            for i in range(card + 1, card + groupSize):
                if i not in count:
                    return False

                if count[i] < straights:
                    return False
                elif count[i] == straights:
                    del count[i]
                else:
                    count[i] -= straights
        
        return True

"""
hand = [1,2,3,6,2,3,4,7,8], groupSize = 3
[1,2,2,3,3,4,6,7,8]
         i

q = {2}
seen = {0,1,3,}
count = 2
prev = 1
curr = 2 

{1:1,2:2,3:2,4:1,6:1,7:1,8:1}

"""

        