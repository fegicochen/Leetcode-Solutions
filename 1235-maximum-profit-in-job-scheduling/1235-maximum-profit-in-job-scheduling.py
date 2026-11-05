class Solution:
    def jobScheduling(self, startTime: list[int], endTime: list[int], profit: list[int]) -> int:
        projects = []
        for s, e, p in zip(startTime, endTime, profit):
            projects.append((s,e,p))
        projects.sort(key=lambda x: (x[0], x[1]))

        memo = {}

        def dfs(i):
            if i == len(projects):
                return 0

            if i in memo:
                return memo[i]
            
            skip_it = dfs(i + 1)
            next_project = len(projects)

            end = projects[i][1]

            l = i+1
            r = len(projects) - 1
            # assumes index r is valid already?
            while l <= r:
                mid = (l + r) // 2
                if projects[mid][0] >= end:
                    next_project = mid
                    r = mid - 1
                else:
                    l = mid + 1
            
            take_it = projects[i][2] + dfs(next_project)
            memo[i] = max(take_it, skip_it)

            return memo[i]
            
        
        return dfs(0)

        