class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        a_indices = []
        b_indices = []
        beautiful = []
        # get a indicies
        a_len = len(a)
        for i in range(len(s) - a_len + 1):
            word = s[i:i + a_len]
            if word == a:
                a_indices.append(i)
        
        print('a_indices = ', a_indices)

        # get b indicies
        b_len = len(b)
        for i in range(len(s) - b_len + 1):
            word = s[i:i + b_len]
            if word == b:
                b_indices.append(i)
        
        print('b_indices = ', b_indices)

        # find if a's are beautiful
        for i in a_indices:
            for j in b_indices:
                if abs(j-i) <= k:
                    beautiful.append(i)
                    break
        
        return beautiful


"""
a_indices = [16, 33]
b_indices = [4, 18]
beautiful = []
"""
        
        