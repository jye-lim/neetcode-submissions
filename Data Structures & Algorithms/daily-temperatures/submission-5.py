class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while len(stack) > 0 and (temperatures[i] > stack[-1][1]):
                j, _ = stack.pop()
                result[j] = i - j
            
            stack.append((i, temperatures[i]))
        return result