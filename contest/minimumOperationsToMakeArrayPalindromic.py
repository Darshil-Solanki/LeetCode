class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)
        graph = defaultdict(set)

        for i in range(n//2):
            a, b = nums[i], nums[n-i-1]
            if a!=b:
                graph[a].add(b)
                graph[b].add(a)

        seen = set()
        ans = 0

        for value in graph:
            if value in seen:
                continue

            stack = [value]
            seen.add(value)
            component_size = 0

            while stack:
                curr = stack.pop()
                component_size += 1
                for nei in graph[curr]:
                    if nei not in seen:
                        seen.add(nei)
                        stack.append(nei)

            ans += component_size - 1
            
        return ans
