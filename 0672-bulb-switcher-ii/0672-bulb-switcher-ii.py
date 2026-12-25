class Solution:
    def flipLights(self,n:int,presses:int)->int:
        n=min(n,3)
        if presses==0:
            return 1
        if presses==1:
            return [2,3,4][n-1]
        if presses==2:
            return [2,4,7][n-1]
        s=set()
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    for m in range(2):
                        c=i+j+k+m
                        if c<=presses and c%2==presses%2:
                            r=[]
                            for b in range(1,n+1):
                                v=1^(i)
                                if b%2==0:
                                    v^=j
                                if b%2==1:
                                    v^=k
                                if b%3==1:
                                    v^=m
                                r.append(v)
                            s.add(tuple(r))
        return len(s)
