class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.set_count = n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        x, y = self.find(x), self.find(y)
        if x == y:
            return False
        
        if self.size[x] < self.size[y]:
            x, y = y, x
        
        self.parent[y] = x
        self.size[x] += self.size[y]
        self.set_count -= 1
        return True
    
    def connected(x, y):
        x, y = self.find(x), self.find(y)
        return x == y
    
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        dsu = DSU(n)
        ans = []

        for x, y in requests:
            u, v = dsu.find(x), dsu.find(y)
            if u != v:
                flag = True
                for ru, rv in restrictions:
                    ru, rv = dsu.find(ru), dsu.find(rv)
                    if (u == ru and v == rv) or (u == rv and v == ru):
                        flag = False
                        break
                if flag:
                    ans.append(True)
                    dsu.union(u, v)
                else:
                    ans.append(False)

            else:
                ans.append(True)
        
        return ans
