class Solution:
    def findHighAccessEmployees(self, access_times: List[List[str]]) -> List[str]:
        if len(access_times) < 3:
            return []

        def hhmm_to_min(s):
            h = int(s[:2])
            m = int(s[2:4])
            mins = h * 60 + m
            return mins
        
        access_times.sort(key=lambda x: (x[0],x[1]))

        l = 0
        res = []
        while l < len(access_times) - 2:
            if access_times[l][0] == access_times[l+2][0]:
                diff = hhmm_to_min(access_times[l+2][1]) - hhmm_to_min(access_times[l][1])
                if diff < 60:
                    res.append(access_times[l][0])
                    l += 1
                    while l > 0 and l < len(access_times) and access_times[l][0] == access_times[l-1][0]:
                        l += 1
                else:
                    l += 1
            else:
                l += 1
                while l < len(access_times) and access_times[l][0] == access_times[l-1][0]:
                        l += 1

        return res

        # Time: O(n log n), Space: O(n)
"""
Input: access_times = [["a","0549"],["b","0457"],["a","0532"],["a","0621"],["b","0540"]]
[["a","0532"],["a","0549"],["a","0621"],["b","0457"],["b","0540"]]
   l             
                                r

0621 = 6 * 60 + 21 = 381
0532 = 5 * 60 + 32 = 332
                      79 < 90


Output: ["a"]

"""


        