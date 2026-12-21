class Solution:
    def possiblyEquals(self,s1:str,s2:str)->bool:
        n,m=len(s1),len(s2)
        d={}
        def dfs(i,j,diff):
            if i==n and j==m:
                return diff==0
            k=(i,j,diff)
            if k in d:
                return d[k]
            res=False
            if i<n and s1[i].isdigit():
                v=0
                p=i
                while p<n and s1[p].isdigit():
                    v=v*10+int(s1[p])
                    p+=1
                    if dfs(p,j,diff+v):
                        res=True
                        break
            elif j<m and s2[j].isdigit():
                v=0
                p=j
                while p<m and s2[p].isdigit():
                    v=v*10+int(s2[p])
                    p+=1
                    if dfs(i,p,diff-v):
                        res=True
                        break
            elif diff>0:
                if j<m:
                    res=dfs(i,j+1,diff-1)
            elif diff<0:
                if i<n:
                    res=dfs(i+1,j,diff+1)
            else:
                if i<n and j<m and s1[i]==s2[j]:
                    res=dfs(i+1,j+1,0)
            d[k]=res
            return res
        return dfs(0,0,0)