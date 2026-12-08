class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []

        for token in tokens:

            if token in {"+", "-", "*", "/"}:
                b = stack.pop()
                a = stack.pop()
                match token:
                    case "+":
                        result = a+b
                        stack.append(result)

                    case "-":
                        result = a-b
                        stack.append(result)
                    case "*":
                        result = a*b
                        stack.append(result)
                    case "/":
                        result = int(a/b)
                        stack.append(result)
            else:
                stack.append(int(token))

        return stack.pop()