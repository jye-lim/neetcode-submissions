class Solution:
    def isValid(self, s: str) -> bool:
        mappings = {"(": ")", "[": "]", "{": "}"}
        stack = []
        for c in s:
            if c in mappings:
                stack.append(c)
            else:
                if len(stack) > 0 and mappings[stack.pop()] == c:
                    continue
                else:
                    return False
        if len(stack) > 0:
            return False
        return True
