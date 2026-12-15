class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        def traverse(land, i, j, row, col, r, c):
            if 0 <= i < row and 0 <= j < col and land[i][j] == 1:
                land[i][j] = 0
                r.append(i)
                c.append(j)
                traverse(land, i, j+1, row, col, r, c)
                traverse(land, i+1, j, row, col, r, c)
            return r, c

        res = []
        row = len(land)
        col = len(land[0])
        for i in range(row):
            for j in range(col):
                if land[i][j] == 1:
                    r = []
                    c = []
                    t1, t2 = traverse(land, i, j, row, col, r, c)
                    ans = [i, j, max(t1), max(t2)]
                    res.append(ans)

        return res