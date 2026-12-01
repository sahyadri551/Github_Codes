class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def gcd(x,y):
            while y:
                x,y=y,x%y
            return x
        def lcm(x,y):
            return x*y//gcd(x,y)
        ab=lcm(a,b)
        bc=lcm(b,c)
        ac=lcm(a,c)
        abc=lcm(ab,c)
        l,r=1,2*10**9
        while l<r:
            m=(l+r)//2
            cnt=m//a+m//b+m//c-m//ab-m//bc-m//ac+m//abc
            if cnt<n:
                l=m+1
            else:
                r=m
        return l
