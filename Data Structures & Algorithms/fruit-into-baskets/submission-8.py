class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        mappings = {}
        result = 0
        max_result = 0
        l = 0
        for r in range(len(fruits)):
            while fruits[r] not in mappings and len(mappings) == 2:
                mappings[fruits[l]] -= 1
                result -= 1
                if mappings[fruits[l]] == 0:
                    del mappings[fruits[l]]
                l += 1
            mappings[fruits[r]] = mappings.get(fruits[r], 0) + 1
            result += 1
            max_result = max(result, max_result)
        return max_result
