class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        diff=[0]*(n+1)
        for i,v in enumerate(lights):
            if v>0:
                left=max(0,i-v)
                right=min(n-1,i+v)
                diff[left]+=1
                diff[right+1]-=1
        prefix=[0]*n
        prefix[0]=diff[0]
        for i in range(1,n):
            prefix[i]+=prefix[i-1]+diff[i]
        ans=0
        count=0
        for i in range(n):
            if prefix[i]==0:
                count+=1
            else:
                ans += (count+2)//3
                count=0
        ans += (count+2)//3
        return ans