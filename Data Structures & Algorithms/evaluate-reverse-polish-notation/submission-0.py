class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            if i not in {"+", "-", "*", "/"}:
                stack.append(int(i))
            else:
                operand1 = stack.pop()
                operand2 = stack.pop()
                if i == "+":
                    stack.append(operand2 + operand1)
                elif i == "-":
                    stack.append(operand2 - operand1)
                elif i == "*":
                    stack.append(operand2 * operand1)
                elif i == "/":
                    stack.append(int(operand2 / operand1))
        return stack[0]