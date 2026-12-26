class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        min_speed = r
        while l <= r:
            duration = 0
            mid = (r + l) // 2
            for p in piles:
                duration += math.ceil(p / mid)

            if duration > h:
                l = mid + 1
            elif duration <= h:
                r = mid - 1
                min_speed = min(min_speed, mid)
            else:
                return mid
        
        return min_speed