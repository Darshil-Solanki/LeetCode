class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, l in enumerate(lights):
            if l:
                diff[max(0, i - l)] += 1
                diff[min(n, i + l + 1)] -= 1
        
        diff[n] += 1

        is_lit = seg_len = ans = 0
        for d in diff:
            is_lit += d

            if is_lit:
                ans += (seg_len + 2) // 3
                seg_len = 0
            else:
                seg_len += 1
        
        return ans
        
