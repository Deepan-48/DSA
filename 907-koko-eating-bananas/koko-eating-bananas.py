class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        low=1
        high=max(piles)
    
        while low<high:
            mid=low+(high-low)//2
            if self.calHours(piles,mid,h):
                high=mid
            else:
                low=mid+1
        return low
    def calHours(self,piles,speed,h):
        hours=0
        for pile in piles:
            hours+=(pile-1)/speed+1
            if hours>h:
                return False
        return True