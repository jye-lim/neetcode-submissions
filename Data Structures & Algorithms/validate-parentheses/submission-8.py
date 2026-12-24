class Solution:
    def isValid(self, s: str) -> bool:
        mappings = {"(": ")", "[": "]", "{": "}"}
        stack = []
        for c in s:
            if c in mappings:
                stack.append(mappings[c])
            else:
                if not stack or stack.pop() != c:
                    return False
        if stack:
            return False
        return True