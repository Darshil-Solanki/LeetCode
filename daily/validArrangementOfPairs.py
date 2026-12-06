class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)

        for start, end in pairs:
            graph[start].append(end)
            degree[start] -= 1
            degree[end] += 1
        
        ans = []
        
        start_node = -1
        for u in degree:
            if degree[u] == -1:
                start_node = u
                break
        
        if start_node == -1:
            start_node = pairs[0][0]

        stack = [start_node]
        while stack:
            node = stack[-1]
            if graph[node]:
                nei = graph[node].pop()
                stack.append(nei)
            else:
                ans.append(stack.pop())


        return [[ans[i+1], ans[i]] for i in range(len(ans)-2, -1, -1)]

