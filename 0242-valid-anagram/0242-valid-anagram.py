class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_list = sorted(s)
        t_list = sorted(t)
        return s_list == t_list

        # Time: O(nlogn), Space: O(n)

        