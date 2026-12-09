class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp={}
        for u,v in mappings:
            if u not in mp:
                mp[u]=set()
            mp[u].add(v)
        
        n=len(s)
        m=len(sub)
        for i in range(n-m+1):
            ok=True
            for j in range(m):
                a=sub[j]
                b=s[i+j]
                if a!=b and (a not in mp or b not in mp[a]):
                    ok=False
                    break
            if ok:
                return True
        return False
