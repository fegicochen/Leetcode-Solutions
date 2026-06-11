class Solution:
    def assignEdgeWeights(self, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def dfs(node, parent):
            max_d = -1

            for nei in adj[node]:
                if nei != parent:
                    max_d = max(max_d, dfs(nei, node))
            
            return max_d + 1
        
        
        return 2**((dfs(1, -1)) - 1) % (10**9 + 7)
            
        
        