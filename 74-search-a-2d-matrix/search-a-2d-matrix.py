class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        """
        i=0
        j=len(matrix[0])-1
        while i<len(matrix) and j>=0:
            if matrix[i][j]==target:
                return True
            elif target>matrix[i][j]:
                i+=1
            else:
                j-=1
        return False
        """
        rows=len(matrix)
        cols=len(matrix[0])
        left=0
        right = rows*cols-1
        while left<=right:
            mid=(left+right)//2
            row = mid//cols
            col=mid%cols
            if matrix[row][col]==target:
                return True
            elif matrix[row][col] < target:
                left = mid+1
            else:
                right=mid-1
        return False