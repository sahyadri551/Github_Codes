class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        tot=sum(nums)
        cur=0
        ans=0
        mn=float('inf')
        for i in range(n):
            cur+=nums[i]
            l=cur//(i+1)
            r=0 if i==n-1 else (tot-cur)//(n-i-1)
            d=abs(l-r)
            if d<mn:
                mn=d
                ans=i
        return ans
