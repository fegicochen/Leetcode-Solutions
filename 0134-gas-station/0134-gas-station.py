class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        n = len(gas)
        diff = [-1] * n

        for i in range(n):
            net = gas[i] - cost[i]
            diff[i] = net

        total = 0
        start = None
        started = False

        for i, d in enumerate(diff):
            if total + d < 0:
                total = 0
                started = False
                continue
            
            if not started:
                total += d
                start = i
                started = True
            else:
                total += d
        
        return start

            


"""
gas = [1,2,3,4,5], cost = [3,4,5,1,2]
3

tank = 8
idx = 4


"""