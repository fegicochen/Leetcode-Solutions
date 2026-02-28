class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == '':
            return ''
        
        count_t = Counter(t)
        window = defaultdict(int)

        have, need = 0, len(count_t)
        res, resLen = [-1, -1], float('inf')
        l = 0

        for r in range(len(s)):
            char = s[r]
            window[char] += 1

            if char in count_t and window[char] == count_t[char]:
                have += 1
            
            while have == need:
                if (r-l+1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1
                
                left_char = s[l]
                window[left_char] -= 1

                if left_char in count_t and window[left_char] < count_t[left_char]:
                    have -= 1
                
                l += 1
        
        l, r = res
        return s[l:r+1] if resLen != float('inf') else ''
        # Time: O(n), Space: O(n)