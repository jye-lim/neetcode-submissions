class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        
        sub_mappings = {}
        for c in s1:
            sub_mappings[c] = sub_mappings.get(c, 0) + 1
        
        win_mappings = {}
        n = len(s1)
        
        for i in range(len(s2)):
            win_mappings[s2[i]] = win_mappings.get(s2[i], 0) + 1
            if i >= n:
                win_mappings[s2[i - n]] -= 1
                if win_mappings[s2[i - n]] == 0:
                    del win_mappings[s2[i - n]]
            
            if all(sub_mappings.get(k) == win_mappings.get(k) for k in sub_mappings):
                return True
            
        return False 