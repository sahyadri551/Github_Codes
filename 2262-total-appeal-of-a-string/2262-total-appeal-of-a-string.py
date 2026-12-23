class Solution:
    def appealSum(self, s: str) -> int:
        res=0
        cur=0
        last=[-1]*26
        for i,c in enumerate(s):
            idx=ord(c)-97
            cur+=i-last[idx]
            res+=cur
            last[idx]=i
        return res
