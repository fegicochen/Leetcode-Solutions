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

        # get b indicies
        b_len = len(b)
        for i in range(len(s) - b_len + 1):
            word = s[i:i + b_len]
            if word == b:
                b_indices.append(i)

        # find if a's are beautiful
        a_p = 0
        b_p = 0
        while a_p < len(a_indices) and b_p < len(b_indices):
            if b_indices[b_p] < (a_indices[a_p] - k):
                b_p += 1
            elif b_indices[b_p] > (a_indices[a_p] + k):
                a_p += 1
            else:
                beautiful.append(a_indices[a_p])
                a_p += 1

        return beautiful
        # Time: O(n * m), Space: O(n)

"""
a_indices = [16, 33]
b_indices = [4, 18]
beautiful = []
"""
        