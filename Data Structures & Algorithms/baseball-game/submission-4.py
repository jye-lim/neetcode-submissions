class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        result = []
        for c in operations:
            if c == "+":
                result.append(result[-2] + result[-1])
            elif c == "D":
                result.append(result[-1] * 2)
            elif c == "C":
                result.pop()
            else:
                result.append(int(c))
        
        return sum(result)