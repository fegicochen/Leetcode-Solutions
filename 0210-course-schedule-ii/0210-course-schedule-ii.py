class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        adj = defaultdict(list)
        indegree = [0] * numCourses

        for course, prereq in prerequisites:
            adj[prereq].append(course)
            indegree[course] += 1
            
        queue = deque()

        for idx, count in enumerate(indegree):
            if count == 0:
                queue.append(idx)
        
        res = []
        while queue:
            node = queue.popleft()
            res.append(node)
            for nei in adj[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    queue.append(nei)
        
        return res if len(res) == numCourses else []
        # Time: O(v + e), Space: O(v + e)
            
        


"""
{0->1, 0->2, 1->3, 3-> 2}
indegree = {1:1, 2:2, 3:1, 0:0}
"""
        