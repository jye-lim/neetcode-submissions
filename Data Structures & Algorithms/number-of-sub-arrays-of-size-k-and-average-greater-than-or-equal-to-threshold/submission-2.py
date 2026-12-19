class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        result = 0
        sum_threshold = k * threshold
        total = 0
        l, r = 0, 0

        while r < len(arr):
            total += arr[r]

            if r >= k:
                total -= arr[l]
                l += 1

            if (r - l + 1 >= k) and total >= sum_threshold:
                result += 1

            r += 1
        
        return result