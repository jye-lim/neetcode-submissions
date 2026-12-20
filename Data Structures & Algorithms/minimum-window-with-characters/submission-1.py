class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        
        t_mappings = {}
        for c in t:
            t_mappings[c] = t_mappings.get(c, 0) + 1
        
        l = 0
        have, need = 0, len(t_mappings)
        result, result_len = [-1, -1], float("inf")
        
        s_mappings = {}
        for r in range(len(s)):
            s_mappings[s[r]] = s_mappings.get(s[r], 0) + 1

            if s[r] in t_mappings and s_mappings[s[r]] == t_mappings[s[r]]:
                have += 1

            while have == need:
                if r - l + 1 < result_len:
                    result = [l, r]
                    result_len = r - l + 1
                s_mappings[s[l]] -= 1
                if s[l] in t_mappings and s_mappings[s[l]] < t_mappings[s[l]]:
                    have -= 1
                l += 1
        l, r = result
        return s[l:r + 1] if result_len != float("inf") else ""