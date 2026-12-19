class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        have = [0] * 26
        seen = [0] * 26

        for c in s1:
            have[ord(c) - ord("a")] += 1
        
        l, r = 0, 0
        while r < len(s2):
            seen[ord(s2[r]) - ord("a")] += 1

            if r >= len(s1):
                seen[ord(s2[l]) - ord("a")] -= 1
                l += 1

            if have == seen:
                return True
            
            r += 1
        
        return False
