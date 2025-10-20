class Solution:
    def rankTeams(self, votes: List[str]) -> str:
        if not votes:
            return ""
        teams = list(votes[0])
        n = len(teams)

        counts = {team: [0] * n for team in teams}

        for vote in votes:
            for pos, team in enumerate(vote):
                counts[team][pos] += 1
        
        teams.sort(key=lambda t: ([-c for c in counts[t]], t))
        return ''.join(teams)

        # Time: O(v * t + t^2), Space: O(t^2)


"""
Input: votes = ["ABC","ACB","ABC","ACB","ACB"]
Output: "ACB"

A = 3 + 3 + 3 + 3 + 3 + 3 = 15
B = 2 + 2 + 1 + 1 + 1 = 7
C = 2 + 2 + 2 + 1 + 1 = 8

points = {'A':15, 'B':7, 'C': 8}
points = {}

teams = 3


"""

        