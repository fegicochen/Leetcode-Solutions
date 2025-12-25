class Solution:
    def defangIPaddr(self, address: str) -> str:
        ret = ''
        for ch in address:
            if ch == '.':
                ret += '[.]'
            else:
                ret += ch
        return ret
        # Time: O(n), Space: O(1)
        