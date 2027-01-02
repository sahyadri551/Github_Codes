class Solution:
    def secondHighest(self,s:str)->int:
        a=b=-1
        for i in s:
            if i.isdigit():
                d=int(i)
                if d>a:
                    b=a
                    a=d
                elif a>d>b:
                    b=d
        return b
