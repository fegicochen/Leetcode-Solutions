class Solution:
    def maximumHappinessSum(self, happiness: List[int], k: int) -> int:
        n = len(happiness)

        sorted_h = sorted(happiness)
        sorted_h.reverse()

        m = 0
        for i in range(n):
            if (sorted_h[i] - m) <= 0:
                sorted_h[i] = 0
            else:
                sorted_h[i] = sorted_h[i] - m
            m += 1
        
        s = 0

        for i in range(k):
            s += sorted_h[i]
        
        return s



"""
happiness = [3,1,0], k = 2
n = 3


"""
        