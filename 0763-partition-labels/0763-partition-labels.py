class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        n = len(s)
        seen = set()
        start = 0
        cur_max = -1
        res = []

        for i in range(n):
            char = s[i]
            seen.add(char)
            for j in range(n - 1, i - 1, -1):
                if s[j] == char:
                    cur_max = max(j,cur_max)
            if i == cur_max:
                res.append(i - start + 1)
                start = i + 1
                cur_max = -1
                continue
        
        return res

            
                

"""
s = "caedbdedda"
     i
     j
start = 0
cur_max = 0
res = []
"""
        