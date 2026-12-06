class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        g={}
        deg={}
        for u,v in pairs:
            if u not in g:
                g[u]=[]
            g[u].append(v)
            deg[u]=deg.get(u,0)+1
            deg[v]=deg.get(v,0)-1
        s=pairs[0][0]
        for k in deg:
            if deg[k]==1:
                s=k
                break
        st=[s]
        path=[]
        while st:
            u=st[-1]
            if u in g and g[u]:
                st.append(g[u].pop())
            else:
                path.append(st.pop())
        path.reverse()
        ans=[]
        for i in range(len(path)-1):
            ans.append([path[i],path[i+1]])
        return ans
