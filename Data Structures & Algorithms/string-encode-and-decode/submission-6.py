class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join([str(len(s)) + "#" + s for s in strs])

    def decode(self, s: str) -> List[str]:
        l, r = 0, 0
        decoded = []
        while r < len(s):
            if s[r] != "#":
                r += 1
                continue
            
            length = int(s[l:r])
            decoded.append(s[r + 1: r + 1 + length])

            l = r + 1 + length
            r = l
        
        return decoded