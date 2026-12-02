class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        lo = 1
        hi = max(piles)

        while lo <= hi:
            mid = (lo + hi) // 2

            hours = 0

            for pile in piles:
                hours += (pile + mid - 1) // mid

            if hours <= h:
                ans = mid
                hi = mid - 1
            else:
                lo = mid + 1

        return ans