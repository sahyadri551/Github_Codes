class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n=len(s)
        p=list(range(n))
        def find(x):
            while p[x]!=x:
                p[x]=p[p[x]]
                x=p[x]
            return x
        for u,v in pairs:
            ru=find(u)
            rv=find(v)
            if ru!=rv:
                p[ru]=rv
        g={}
        for i in range(n):
            r=find(i)
            if r not in g:
                g[r]=[[],[]]
            g[r][0].append(i)
            g[r][1].append(s[i])
        res=['']*n
        for r in g:
            idx,ch=g[r]
            ch.sort()
            for i in range(len(idx)):
                res[idx[i]]=ch[i]
        return "".join(res)
