class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # min h = len(piles)
        # max k = max(piles), at min k
        # create [1...max_k] eating rate
        # bin search while checking against h (target)
        # keep result tracker of min k

        max_k = max(piles)
        result = max_k

        l, r = 1, max_k
        while l <= r:
            mid = (l + r) // 2
            curr_h = 0
            for p in piles:
                curr_h += math.ceil(p / mid)

            if curr_h > h:
                l = mid + 1
            else:
                result = min(result, mid)
                r = mid - 1
        
        return result