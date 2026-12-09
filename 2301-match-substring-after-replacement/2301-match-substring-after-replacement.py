class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m=len(s)
        n=len(sub)
        mapping=defaultdict(set)
        for d in mappings:
            mapping[d[0]].add(d[1])
        for i in range(m-n+1):
            for j in range(n):
                if s[i+j]!=sub[j] and s[i+j] not in mapping[sub[j]]:
                    break
                if j==n-1:
                    return True
        return False