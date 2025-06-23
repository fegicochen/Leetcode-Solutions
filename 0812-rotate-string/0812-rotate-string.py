class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        copy = list(s)
        
        for i in range(len(s)):
            popped = copy[0]
            copy.pop(0)
            copy.append(popped)
            if copy == list(goal):
                return True
            if copy == list(s):
                return False


        