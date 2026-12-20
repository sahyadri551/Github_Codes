class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        ans=0
        for i in range(n):
            mn=mx=nums[i]
            for j in range(i,n):
                if nums[j]<mn:
                    mn=nums[j]
                if nums[j]>mx:
                    mx=nums[j]
                ans+=mx-mn
        return ans
