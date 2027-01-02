# https://leetcode.com/problems/daily-temperatures/


class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        output = [0] * len(temperatures)
        stack = []

        for idx, temperature in enumerate(temperatures):
            while stack and temperature > temperatures[stack[-1]]:
                prev_idx = stack.pop()
                output[prev_idx] = idx - prev_idx

            stack.append(idx)

        return output
