class Solution(object):
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        """
        n=len(temperatures)
        r=[0]*n
        for i in range(n):
            for j in range(i+1,n):
                if temperatures[j]>temperatures[i]:
                    r[i]=j-i
                    break
        return r
        """
        n=len(temperatures)
        stack=[]
        ans=[0]*n
        for i in range(n):
            while stack and temperatures[i]>temperatures[stack[-1]]:
                prev=stack.pop()
                ans[prev]=i-prev
            stack.append(i)
        return ans