class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        if not asteroids:
            return []
        stack = [asteroids[0]]
        for i in range(1, len(asteroids)):
            if stack and stack[-1] > 0 and asteroids[i] < 0:
                while stack and stack[-1] > 0 and asteroids[i] < 0:
                    if abs(stack[-1]) == abs(asteroids[i]):
                        stack.pop()
                        break
                    elif abs(stack[-1]) > abs(asteroids[i]):
                        break
                    else:
                        stack.pop()
                else:
                    stack.append(asteroids[i])
            else:
                stack.append(asteroids[i])
        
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
        