class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n=len(nums)
        p=[1]*n
        s=[1]*n
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                p[i]=p[i-1]+1
        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                s[i]=s[i+1]+1
        ans=max(p)
        for i in range(n):
            if i>0 and i<n-1 and nums[i-1]<=nums[i+1]:
                ans=max(ans,p[i-1]+1+s[i+1])
            if i>0:
                ans=max(ans,p[i-1]+1)
            if i<n-1:
                ans=max(ans,s[i+1]+1)
        return ans

