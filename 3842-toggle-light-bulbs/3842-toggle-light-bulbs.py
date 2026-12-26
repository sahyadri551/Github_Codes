class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        a=[0]*101
        for i in bulbs:
            a[i]^=1
        r=[]
        for i in range(1,101):
            if a[i]:
                r.append(i)
        return r
