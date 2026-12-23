class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)

        for i, n in enumerate(temperatures):
            while stack and n > stack[-1][0]:
                _, j = stack.pop()
                result[j] = i - j
            stack.append([n, i])
        return result