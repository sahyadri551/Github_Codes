class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        k=m
        for i in range(n):
            if group[i]==-1:
                group[i]=k
                k+=1
        ig=[[] for _ in range(n)]
        idg=[0]*n
        gg=[[] for _ in range(k)]
        dgg=[0]*k
        for i in range(n):
            for j in beforeItems[i]:
                ig[j].append(i)
                idg[i]+=1
                if group[j]!=group[i]:
                    gg[group[j]].append(group[i])
                    dgg[group[i]]+=1
        def topo(g,ind,cnt):
            q=[i for i in range(cnt) if ind[i]==0]
            p=0
            while p<len(q):
                u=q[p]
                p+=1
                for v in g[u]:
                    ind[v]-=1
                    if ind[v]==0:
                        q.append(v)
            return q if len(q)==cnt else []
        io=topo(ig,idg,n)
        if not io:
            return []
        go=topo(gg,dgg,k)
        if not go:
            return []
        mp=[[] for _ in range(k)]
        for i in io:
            mp[group[i]].append(i)
        ans=[]
        for i in go:
            ans.extend(mp[i])
        return ans
