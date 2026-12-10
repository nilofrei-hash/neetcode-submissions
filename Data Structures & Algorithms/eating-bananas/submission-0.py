import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        left = math.ceil(sum(piles) / h)
        right = max(piles)

        while left < right:
            mid = (left + right) // 2

            Stunden = 0

            for pile in piles:
                Stunden += math.ceil(pile / mid)

            if Stunden > h:
                left = mid + 1
            else:
                right = mid

        return left