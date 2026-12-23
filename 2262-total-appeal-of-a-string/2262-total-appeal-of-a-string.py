class Solution:
    def appealSum(self, s: str) -> int:
        res=0
        last={}
        prev=0
        n=len(s)
        for i in range(n):
            prev+=i-last.get(s[i],-1)
            res+=prev
            last[s[i]]=i
        return res