class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range(len(tokens)):
            lastIndex = len(stack) - 1
            match tokens[i]:
                case "+":
                    stack[lastIndex - 1] = int(stack[lastIndex - 1]) + int(stack.pop())
                case "-":
                    stack[lastIndex - 1] = stack[lastIndex - 1] - int(stack.pop())
                case "*":
                    stack[lastIndex - 1] = stack[lastIndex - 1] * int(stack.pop())
                case "/":
                    stack[lastIndex - 1] = math.trunc(stack[lastIndex - 1] / int(stack.pop()))
                case _:
                    stack.append(int(tokens[i]))

        return stack[0]
