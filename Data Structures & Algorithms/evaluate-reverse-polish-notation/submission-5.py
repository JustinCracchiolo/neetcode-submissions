class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        operators = {"+", "-", "*", "/"}
        arr = []

        for i, t in enumerate(tokens):
            if t not in operators:
                arr.append(t)
            else:
                op = t
                t2, t1 = int(arr[-1]), int(arr[-2])
                arr.pop()
                arr.pop()
                if op == "+":
                    arr.append(t1 + t2)
                elif op == "-":
                    arr.append(t1 - t2)
                elif op == "*":
                    arr.append(t1 * t2)
                else:
                    arr.append(t1 / t2)

        return int(arr[0])


