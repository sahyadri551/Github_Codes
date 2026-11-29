class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        p=list(range(n))
        def find(x):
            while p[x]!=x:
                p[x]=p[p[x]]
                x=p[x]
            return x
        res=[]
        for u,v in requests:
            pu,pv=find(u),find(v)
            if pu==pv:
                res.append(True)
                continue
            ok=True
            for x,y in restrictions:
                px,py=find(x),find(y)
                if (px==pu and py==pv) or (px==pv and py==pu):
                    ok=False
                    break
            if ok:
                p[pu]=pv
                res.append(True)
            else:
                res.append(False)
        return res
