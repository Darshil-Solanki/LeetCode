class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, u, v):
        pu, pv = self.find(u), self.find(v)
        if pu != pv:
            if self.rank[pu] < self.rank[pv]:
                self.parent[pu] = pv
            elif self.rank[pu] > self.rank[pv]:
                self.parent[pv] = pu
            else:
                self.rank[pu] += 1
                self.parent[pv] = pu
    

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        dsu = DSU(n)

        for u, v in pairs:
            dsu.union(u, v)
        
        alias = defaultdict(list)
        for i in range(n):
            parent = dsu.find(i)
            alias[parent].append(s[i])
        
        for i in alias:
            alias[i].sort(reverse=True)
        
        ans = []
        for i in range(n):
            ans.append(alias[dsu.find(i)].pop())
        
        return "".join(ans)
