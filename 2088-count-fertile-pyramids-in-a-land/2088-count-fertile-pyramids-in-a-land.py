class Solution:
    def countPyramids(self,grid:list[list[int]])->int:
        m,n=len(grid),len(grid[0])
        a=[[0]*n for _ in range(m)]
        ans=0
        for i in range(m-1,-1,-1):
            for j in range(n):
                if grid[i][j]:
                    if i+1<m:
                        l=a[i+1][j-1] if j-1>=0 else 0
                        c=a[i+1][j]
                        r=a[i+1][j+1] if j+1<n else 0
                        a[i][j]=1+min(l,c,r)
                    else:
                        a[i][j]=1
                    if a[i][j]>1:
                        ans+=a[i][j]-1
        b=[[0]*n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    if i-1>=0:
                        l=b[i-1][j-1] if j-1>=0 else 0
                        c=b[i-1][j]
                        r=b[i-1][j+1] if j+1<n else 0
                        b[i][j]=1+min(l,c,r)
                    else:
                        b[i][j]=1
                    if b[i][j]>1:
                        ans+=b[i][j]-1
        return ans
