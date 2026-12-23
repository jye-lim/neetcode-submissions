class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        mappings = {}
        result = 0
        l = 0

        for r in range(len(fruits)):
            mappings[fruits[r]] = mappings.get(fruits[r], 0) + 1
            while len(mappings) > 2:
                mappings[fruits[l]] -= 1
                if mappings[fruits[l]] == 0:
                    mappings.pop(fruits[l])
                l += 1
            result = max(result, r - l + 1)
        
        return result