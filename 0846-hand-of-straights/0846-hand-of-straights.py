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
        # Time: O(n log n), Space: O(n)