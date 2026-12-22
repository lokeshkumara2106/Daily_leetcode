class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for c in s:
            d[c]=d.get(c,0)+1
        temp=sorted(d.items(),key=lambda x:x[1])
        n=len(temp)
        res=0
        for i in range(n-k):
            res+=temp[i][1]
        return res