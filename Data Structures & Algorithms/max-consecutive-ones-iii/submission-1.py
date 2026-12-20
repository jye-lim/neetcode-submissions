class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        result = 0
        l = 0
        mappings = {0: 0, 1: 0}

        for r in range(len(nums)):
            mappings[nums[r]] += 1
            while mappings[0] > k:
                mappings[nums[l]] -= 1
                l += 1
            result = max(result, r - l + 1)
        return result