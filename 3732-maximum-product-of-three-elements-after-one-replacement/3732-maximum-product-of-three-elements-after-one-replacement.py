class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a=0
        b=0
        for i in nums:
            v=i if i>=0 else -i
            if v>a:
                b=a
                a=v
            elif v>b:
                b=v
        return a*b*100000
