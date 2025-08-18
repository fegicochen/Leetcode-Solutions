class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        ops = ['+', '-', '*', '/']
        for token in tokens:
            if token not in ops:
                stack.append(int(token))
            else:
                b = stack.pop()
                a = stack.pop()
                if token == "+":
                    stack.append(a+b)
                elif token == "-":
                    stack.append(a-b)
                elif token == '*':
                    stack.append(int(a*b))
                elif token == "/":
                    stack.append(int(a/b))
        return stack.pop()

        # Time: O(n), Space: O(n)



        