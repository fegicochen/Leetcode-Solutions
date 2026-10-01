from collections import defaultdict, deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        indegree = [0] * numCourses
        adj = defaultdict(list)

        for course, prereq in prerequisites:
            adj[prereq].append(course)
            indegree[course] += 1
        
        queue = deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
        
        courses_taken = 0

        while queue:
            curr = queue.popleft()
            courses_taken += 1

            for course in adj[curr]:
                indegree[course] -= 1

                if indegree[course] == 0:
                    queue.append(course)

        return courses_taken == numCourses
        # Time: O(v + e), Space: O(v + e)



        