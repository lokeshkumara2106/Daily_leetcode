class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n=len(nums)
        forward=[1]*n
        backward=[1]*n
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                forward[i]=forward[i-1]+1
        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                backward[i]=backward[i+1]+1
        maxii=max(forward)
        for i in range(n):
            if i==0:
                if n>1:
                    maxii=max(maxii,backward[1]+1)
            elif i==n-1:
                if n>1:
                    maxii=max(maxii,forward[n-2]+1)
            else:
                if nums[i-1]<=nums[i+1]:
                    maxii=max(maxii,forward[i-1]+1+backward[i+1])
                else:
                    maxii=max(maxii,forward[i-1]+1,backward[i+1]+1)
        return maxii