class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        for i in range(len(bulbs)):
            d[bulbs[i]]=d.get(bulbs[i],0)+1
        res=[]
        for k,v in d.items():
            if v%2!=0:
                res.append(k)
        res.sort()
        return res