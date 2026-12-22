class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mappings = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if c not in mappings:
                stack.append(c)
            else:
                if len(stack) == 0 or mappings[c] != stack.pop():
                    return False
        
        if len(stack) == 0:
            return True
        return False