class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        n = len(nums)
        #rot=bisect_left(nums,True,key=lambda n:n<=nums[-1])

        # Find rotation index
        lo = 0
        hi = n - 1

        while lo < hi:
            mid = (lo + hi) // 2

            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid

        rot = lo

        # Binary search
        lo = 0
        hi = n - 1

        while lo <= hi:
            mid = (lo + hi) // 2
            real = (mid + rot) % n

            if nums[real] == target:
                return real

            if nums[real] < target:
                lo = mid + 1
            else:
                hi = mid - 1

        return -1
        