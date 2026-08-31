from collections import defaultdict
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        # setup graph
        graph = defaultdict(list)
        for u, v in pairs:
            graph[u].append(v)
            graph[v].append(u)

        res = list(s)
        visited = set()

        # make dfs function
        def dfs(i, connected_components):
            if i in visited:
                return
            
            visited.add(i)
            connected_components.append(i)

            for nei in graph[i]:
                dfs(nei, connected_components)

            
        # iterate through each idx and find connected components then sort and put into res

        for i in range(len(s)):
            if i in visited:
                continue

            connected_components = []
            chars = []
    
            dfs(i, connected_components)

            for idx in connected_components:
                chars.append(s[idx])

            connected_components.sort()
            chars.sort()

            for char, idx in zip(chars, connected_components):
                res[idx] = char
        
        return ''.join(res)
        # Time: O(n + m), Space: O(n + m)
