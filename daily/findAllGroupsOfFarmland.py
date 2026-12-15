class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])

        ans = []
        for i, row in enumerate(land):
            for j, farm in enumerate(row):
                if farm:
                    x2, y2 = i, j
                    while y2+1<n and land[i][y2+1]:
                        y2 += 1
                        land[i][y2] = 0
                    
                    while x2+1<m and land[x2+1][j]:
                        x2 += 1
                        for k in range(j, y2+1):
                            land[x2][k] = 0
                    
                    ans.append([i, j, x2, y2])
            
        return ans
