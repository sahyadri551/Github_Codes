class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for i in range(len(operations)):
            a,b=operations[i]
            j=d[a]
            nums[j]=b
            del d[a]
            d[b]=j
        return nums
