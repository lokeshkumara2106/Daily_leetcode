class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        res=0
        for i in range(n):
            mini=float('inf')
            maxi=float('-inf')
            for j in range(i,n):
                mini=min(mini,nums[j])
                maxi=max(maxi,nums[j])
                res+=(maxi-mini)
        return res