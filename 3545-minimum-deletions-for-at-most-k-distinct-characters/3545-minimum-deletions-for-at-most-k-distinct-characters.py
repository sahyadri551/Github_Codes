class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        if len(d)<=k:
            return 0
        v=sorted(d.values())
        ans=0
        for i in range(len(v)-k):
            ans+=v[i]
        return ans
