class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        if sum(nums) < target:
            return 0
        result = float("inf")
        total = 0
        l = 0
        for r in range(len(nums)):
            total += nums[r]
            while total - nums[l] >= target:
                total -= nums[l]
                l += 1
            if total >= target:
                result = min(result, r - l + 1)
        return result