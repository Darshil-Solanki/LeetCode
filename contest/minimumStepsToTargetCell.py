class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        m, n = len(grid), len(grid[0])
        min_distance = [[float("inf")]*n for _ in range(m)]
        tr, tc = target
        heap = []

        for i in range(1, m-1): # left and right row
            if grid[i][0] & (1<<3):
                min_distance[i][0] = 1
                heap.append((1, i, 0))
            if grid[i][n-1] & (1<<1):
                min_distance[i][n-1] = 1
                heap.append((1, i, n-1))
                

        for j in range(1, n-1): # top and bottom row
            if grid[0][j] & 1:
                min_distance[0][j] = 1
                heap.append((1, 0, j))
            if grid[m-1][j] & 1<<2:
                min_distance[m-1][j] = 1
                heap.append((1, m-1, j))

        if (grid[0][0] & 1) or (grid[0][0] & (1<<3)):
            min_distance[0][0] = 1
            heap.append((1, 0, 0))

        if (grid[0][n-1] & 1) or (grid[0][n-1] & (1<<1)):
            min_distance[0][n-1] = 1
            heap.append((1, 0, n-1))

        if (grid[m-1][0] & (1<<3)) or (grid[m-1][0] & (1<<2)):
            min_distance[m-1][0] = 1
            heap.append((1, m-1, 0))

        if (grid[m-1][n-1] & (1<<2)) or (grid[m-1][n-1] & (1<<1)):
            min_distance[m-1][n-1] = 1
            heap.append((1, m-1, n-1))
        
        while heap:
            dist, i, j = heappop(heap)
            if dist > min_distance[i][j]:
                continue

            if i == tr and j == tc:
                return dist

            new_dist = dist + 1
            if i>0 and grid[i][j] & (1<<0):
                if new_dist < min_distance[i-1][j]:
                    min_distance[i-1][j] = new_dist
                    heappush(heap, (new_dist, i-1, j))
            if i<m-1 and grid[i][j] & (1<<2):
                if new_dist < min_distance[i+1][j]:
                    min_distance[i+1][j] = new_dist
                    heappush(heap, (new_dist, i+1, j))
            if j>0 and grid[i][j] & (1<<3):
                if new_dist < min_distance[i][j-1]:
                    min_distance[i][j-1] = new_dist
                    heappush(heap, (new_dist, i, j-1))
            if j<n-1 and grid[i][j] & (1<<1):
                if new_dist < min_distance[i][j+1]:
                    min_distance[i][j+1] = new_dist
                    heappush(heap, (new_dist, i, j+1))

        return -1
