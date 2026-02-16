class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for a in asteroids:
            while stack and stack[-1] > 0 and a < 0:
                if stack[-1] < -a:
                    stack.pop()
                    continue
                elif stack[-1] == -a:
                    stack.pop()
                    break
                else:
                    break
            else:
                stack.append(a)
        
        return stack

"""
asteroids = [10,2,-5]
stack = [10,  
while stack:
    while (s > 0 and n < 0):
        if abs(s) == abs(n):
            pop
            continue
        if abs(s) > abs(n):
            continue
        else:
            pop
            append
    else:
        append
return stack
[
"""
        