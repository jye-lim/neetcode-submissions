class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mappings = {}
        result = 0
        l = 0
        for r in range(len(s)):
            mappings[s[r]] = mappings.get(s[r], 0) + 1
            majority = max(mappings.values())
            while r - l + 1 > k + majority:
                mappings[s[l]] -= 1
                l += 1
            result = max(sum(mappings.values()), result)
        return result