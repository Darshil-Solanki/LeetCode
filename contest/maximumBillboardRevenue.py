class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n = len(positions)

        left = [0] * (n + 1)

        for i in range(n):
            j = bisect_right(positions, positions[i] - gap, 0, i)
            left[i + 1] = max(left[i], revenue[i] + left[j])

        right = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            j = bisect_left(positions, positions[i] + gap, i + 1)
            right[i] = max(right[i + 1], revenue[i] + right[j])

        ans = left[n]

        for i in range(n):
            l = bisect_right(positions, positions[i] - 2 * gap, 0, i)
            r = bisect_left(positions, positions[i] + 2 * gap, i + 1)

            total = boost * revenue[i] + left[l] + right[r]

            ans = max(ans, total)

        return ans

        
        # @cache
        # def dp(pos, i, digital):
        #     if i == n:
        #         return 0

        #     make_normal = (dp(positions[i], i+1, digital) + revenue[i]) if ((positions[i] - pos) >= gap) else 0
        #     make_digital = (dp(positions[i]+gap, i+1, False) + revenue[i]*boost) if (digital and ((positions[i] - pos) >= (gap * 2))) else 0
        #     dont_make = dp(pos, i+1, digital)

        #     return max(make_normal, make_digital, dont_make)


        # return dp(positions[0] - (gap*2), 0, True)
        
