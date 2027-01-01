# https://leetcode.com/problems/evaluate-reverse-polish-notation/


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        operators = {"+", "-", "*", "/"}

        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                second, first = stack.pop(), stack.pop()

                if token == "+":
                    stack.append(first + second)
                elif token == "-":
                    stack.append(first - second)
                elif token == "*":
                    stack.append(first * second)
                else:
                    stack.append(int(first / second))

                    # result = abs(first) // abs(second)
                    # if (first < 0) != (second < 0):
                    #     result = -result
                    # stack.append(result)

        return stack[0]
