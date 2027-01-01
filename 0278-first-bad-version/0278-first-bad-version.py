class Solution:
    def firstBadVersion(self, n: int) -> int:
        i=1
        j=n
        while i<j:
            k=i+(j-i)//2
            if isBadVersion(k):
                j=k
            else:
                i=k+1
        return i
