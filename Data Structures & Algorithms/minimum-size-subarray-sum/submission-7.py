class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        result = float("inf")
        total = 0
        l, r = 0, 0

        while r < len(nums):
            total += nums[r]
            if total == target:
                result = min(result, r - l + 1)
                r += 1
            elif total < target:
                r += 1
            else:
                result = min(result, r - l + 1)
                total -= nums[r]
                total -= nums[l]
                l += 1

        return result if result != float("inf") else 0
