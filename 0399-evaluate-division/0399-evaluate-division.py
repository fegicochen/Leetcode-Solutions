class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = defaultdict(list)
        for (a, b), val in zip(equations, values):
            graph[a].append((b, val))
            graph[b].append((a, 1/val))
        
        def dfs(curr, target, visited):
            if curr == target:
                return 1.0
            
            visited.add(curr)

            for neighbor, val in graph[curr]:
                if neighbor not in visited:
                    result = dfs(neighbor, target, visited)
                    if result != -1.0:
                        return val * result
            
            return -1.0

        res = []
        for a, b in queries:
            if a not in graph or b not in graph:
                res.append(-1.0)
            else:
                res.append(dfs(a, b, set()))
                
        return res
        # Time: O(Q * N), Space: O(N)

"""
{a:(b, 2), b: (a, 1/2), b: (c, 3), c: (b, 1/3)}

if a and c in graph:
    a -> b = 2
    b -> c = 3
    multiply = 6
if a or c not in graph:
    append -1.0

"""

        