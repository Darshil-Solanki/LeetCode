class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        ans = 0
        n = len(nums)
        
        for i in range(n):
            mx, mn = float("-inf"), float("inf")
            for j in range(i, n):
                mx, mn = max(mx, nums[j]), min(mn, nums[j])
                ans += (mx/mn)

        return ans
                
