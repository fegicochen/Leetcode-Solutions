class Solution:
    def assignEdgeWeights(self, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def dfs(node, parent):
            child_depths = [-1]

            for nei in adj[node]:
                if nei != parent:
                    child_depths.append(dfs(nei, node))
            
            return 1 + max(child_depths)
        
        
        return 2**((dfs(1, -1)) - 1) % (10**9 + 7)
            
        
        