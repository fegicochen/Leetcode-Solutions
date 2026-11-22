from collections import defaultdict, deque
class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        graph = defaultdict(list)
        email_to_name = {}
        for acc in accounts:
            name, first = acc[0], acc[1]
            graph[first]
            email_to_name[first] = name
            for i in range(2,len(acc)):
                graph[first].append(acc[i])
                graph[acc[i]].append(first)
                email_to_name[acc[i]] = name
        
        res = []
        visited = set()

        for email in graph:
            if email in visited:
                continue

            emails = []

            q = deque([email])
            visited.add(email)
            while q:
                node = q.popleft()
                emails.append(node)
                for nei in graph[node]:
                    if nei in visited:
                        continue
                    q.append(nei)
                    visited.add(nei)

            emails.sort()
            name = email_to_name[email]
            res.append([name] + emails)
        
        return res
        # n = total emails. Time: O(n log n), Space: O(n)


"""

graph = {johnsmith@mail.com: [john_newyork@mail.com, john00@mail.com]
        john_newyork@mail.com: [johnsmith@mail.com]
        john00@mail.com: [johnsmith@mail.com]
}
email_to_name = {johnsmith@mail.com: John}

johnsmith@mail.com - john_newyork@mail.com
    |
john00@mail.com

mary@mail.com

johnnybravo@mail.com


"""