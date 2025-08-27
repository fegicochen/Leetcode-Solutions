class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p) > len(s):
            return []
        
        pCount, sCount = {}, {}
        for i in range(len(p)):
            pCount[p[i]] = 1 + pCount.get(p[i], 0)
            sCount[s[i]] = 1 + sCount.get(s[i], 0)
        
        res = [0] if sCount == pCount else []
        
        l = 0
        r = len(p) - 1

        while r < len(s) - 1:
            sCount[s[l]] -= 1
            if sCount[s[l]] == 0:
                del sCount[s[l]]
            l += 1
            r += 1
            sCount[s[r]] = 1 + sCount.get(s[r], 0)
            if sCount == pCount:
                res.append(l)
        return res

        # Time: O(n), Space: O(1)

        






        