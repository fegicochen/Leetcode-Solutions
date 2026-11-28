class Solution:
    def calPoints(self, operations: list[str]) -> int:
        record = []
        for op in operations:
            if op == '+':
                record.append(record[-1] + record[-2])
            elif op == 'D':
                record.append(record[-1] * 2)
            elif op == 'C':
                record.pop()
            else:
                record.append(int(op))

        if not record:
            return 0
        
        return sum(record)


"""
record = []
x is new score
+ = sum of prev 2 scores
d = double prev score
c = remove prev score

sum record


ops = ["5","2","C","D","+"]
record = [5,10,15]


ops = ["5","-2","4","C","D","9","+","+"]

"""
        