class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i,num in enumerate(nums):
            d[num]=i
        for x,y in operations:
            ind=d[x]
            nums[ind]=y
            d[y] = ind
            del d[x]
        return nums