class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n=len(nums)
        left=[2]*n
        right=[2]*n
        left[0]=1
        right[-1]=1
        for i in range(2,n):
            if nums[i]-nums[i-1]==nums[i-1]-nums[i-2]:
                left[i]=left[i-1]+1
        for i in range(n-3,-1,-1):
            if nums[i+1]-nums[i]==nums[i+2]-nums[i+1]:
                right[i]=right[i+1]+1
        maxii=max(max(left),max(right))
        for i in range(n):
            if i>0:
                maxii=max(maxii,left[i-1]+1)
            if i<n-1:
                maxii=max(maxii,right[i+1]+1)
            if 0<i<n-1:
                delta=nums[i+1]-nums[i-1]
                if delta%2==0:
                    d=delta//2
                    length=3
                    if i>1 and nums[i-1]-nums[i-2]==d:
                        length+=left[i-1]-1
                    if i<n-2 and nums[i+2]-nums[i+1]==d:
                        length+=right[i+1]-1
                    maxii=max(maxii, length)
        return maxii