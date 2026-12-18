class Solution:
    def minimumCost(self,nums:List[int],cost:List[int],k:int)->int:
        n=len(nums)
        p=[0]*n
        c=[0]*n
        p[0]=nums[0]
        c[0]=cost[0]
        for i in range(1,n):
            p[i]=p[i-1]+nums[i]
            c[i]=c[i-1]+cost[i]
        dp=[0]*(n+1)
        for i in range(n-1,-1,-1):
            ans=float('inf')
            for j in range(i+1,n+1):
                cur=(p[j-1]+k)*(c[j-1]-(c[i-1] if i>0 else 0))+dp[j]+k*(c[n-1]-c[j-1])
                if cur<ans:
                    ans=cur
            dp[i]=ans
        return dp[0]
