class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_occurrence = {char: i for i, char in enumerate(s)}

        start = 0
        cur_max = 0
        res = []

        for i, char in enumerate(s):
            cur_max = max(last_occurrence[char], cur_max)

            if i == cur_max:
                res.append(cur_max - start + 1)
                start = i + 1
                
        return res

            
                

"""
s = "ababcbacadefegdehijhklij"
                     i
start = 0
cur_max = 8
res = []
"""
        