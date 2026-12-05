class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
        tot = sum(nums)
        if tot == k:
            return []

        ans = sorted(nums)
        n = len(nums)
        prefix_sum = 0

        for i, num in enumerate(ans):
            if prefix_sum + num == k:
                if ans[n-1] > ans[i]:
                    return ans[:i] + [ans[n-1]] + ans[i:n-1]
                if ans[0] == ans[n-1]:
                    return []
                return ans[1:] + [ans[0]] 
            prefix_sum += num
            if prefix_sum > k:
                break

        return ans
