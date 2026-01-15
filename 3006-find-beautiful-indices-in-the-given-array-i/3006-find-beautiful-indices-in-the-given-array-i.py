class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        a_idx = []
        b_idx = []

        for i in range(len(s) - len(a) + 1):
            if s[i:i + len(a)] == a:
                a_idx.append(i)

        
        for i in range(len(s) - len(b) + 1):
            if s[i:i + len(b)] == b:
                b_idx.append(i)
        
        ans = []

        a_pointer = 0
        b_pointer = 0

        while a_pointer < len(a_idx) and b_pointer < len(b_idx):
            if a_idx[a_pointer] - k > b_idx[b_pointer]:
                b_pointer += 1
            elif a_idx[a_pointer] + k < b_idx[b_pointer]:
                a_pointer += 1
            else:
                ans.append(a_idx[a_pointer])
                a_pointer += 1
        
        return ans
        # Time: O(n*m + n*p), Space: O(n)



"""
for i in range(len(s))
a_i = [16, 33]

for i in range(len(s))
b_i = [4, 18]

abs(16 - 4) <= 15
12 <= 15
true

res = [16, 33]

len(s) = 35
len(a) = 2
len(b) = 8

35-2 = 33


"""
        