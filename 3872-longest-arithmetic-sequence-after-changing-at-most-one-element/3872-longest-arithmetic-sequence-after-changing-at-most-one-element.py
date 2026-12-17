class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n=len(nums)
        l=[2]*n
        r=[2]*n
        for i in range(2,n):
            if nums[i]-nums[i-1]==nums[i-1]-nums[i-2]:
                l[i]=l[i-1]+1
        for i in range(n-3,-1,-1):
            if nums[i+1]-nums[i]==nums[i+2]-nums[i+1]:
                r[i]=r[i+1]+1
        ans=min(n,max(max(l),max(r))+1)
        for i in range(1,n-1):
            if (nums[i+1]-nums[i-1])%2==0:
                d=(nums[i+1]-nums[i-1])//2
                c=3
                if i>=2 and nums[i-1]-nums[i-2]==d:
                    c+=l[i-1]-1
                if i<=n-3 and nums[i+2]-nums[i+1]==d:
                    c+=r[i+1]-1
                if c>ans:
                    ans=c
        return ans
