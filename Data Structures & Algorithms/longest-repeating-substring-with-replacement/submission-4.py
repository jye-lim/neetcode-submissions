class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mappings = {}
        l = 0
        length = 0

        for r in range(len(s)):
            mappings[s[r]] = mappings.get(s[r], 0) + 1
            majority = max(mappings.values())

            while r - l + 1 - majority > k:
                mappings[s[l]] -= 1
                l += 1
            
            length = max(length, r - l + 1)
        return length