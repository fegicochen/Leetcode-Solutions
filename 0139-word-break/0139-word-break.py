class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        word_set = set(wordDict)

        max_word_len = 0
        for w in wordDict:
            if len(w) > max_word_len:
                max_word_len = len(w)
        
        dp = [False] * (n + 1)
        dp[0] = True

        i = 1
        while i <= n:
            start_j = i - max_word_len
            if start_j < 0:
                start_j = 0
            
            j = start_j
            while j < i:
                if dp[j]:
                    piece = s[j:i]
                    if piece in word_set:
                        dp[i] = True
                        break
                j += 1
            
            i += 1
        
        return dp[n]
        # Time: O(n), Space: O(n)
























        # n = len(s)
        # word_set = set(wordDict)

        # def dfs(i):
        #     if i == n:
        #         return True
            
        #     j = i + 1
        #     while j <= n:
        #         piece = s[i:j]
        #         if piece in word_set:
        #             if dfs(j):
        #                 return True
        #         j += 1
            
        #     return False
        
        # return dfs(0)
        







"""
Input: s = "leetcode", wordDict = ["leet","code"] i = 0 j = 4
i = 4 j = 8
i = 8

Output: true

"""
        