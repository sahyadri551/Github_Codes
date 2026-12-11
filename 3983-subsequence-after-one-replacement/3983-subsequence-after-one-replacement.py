class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n=len(s)
        m=len(t)
        if n>m:
            return False
        p=[m]*(n+1)
        p[0]=-1
        j=0
        for i in range(n):
            while j<m and t[j]!=s[i]:
                j+=1
            if j<m:
                p[i+1]=j
                j+=1
            else:
                break
        if p[n]<m:
            return True
        u=[-1]*(n+1)
        u[n]=m
        j=m-1
        for i in range(n-1,-1,-1):
            while j>=0 and t[j]!=s[i]:
                j-=1
            if j>=0:
                u[i]=j
                j-=1
            else:
                break
        for i in range(n):
            if p[i]+1<u[i+1]:
                return True
        return False
