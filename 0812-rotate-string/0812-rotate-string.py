class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        # if len(s) != len(goal):
        #     return False
        # copy = list(s)
        # for i in range(len(s)):
        #     popped = copy.pop(0)
        #     copy.append(popped)
        #     if copy == list(goal):
        #         return True
        # return s == goal
        # # Time: O(n^2), Space: O(n)

        return len(s) == len(goal) and goal in s+s


        