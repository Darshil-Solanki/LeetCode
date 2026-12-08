class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        prefix_sum = [0]
        
        for num in nums:
            prefix_sum.append(prefix_sum[-1] + num)
        
        tot = prefix_sum[-1]
        n = len(nums)
        ans = -1
        min_avg = float("inf")

        for i, num in enumerate(nums):
            first = prefix_sum[i+1] // (i+1)
            last = ((tot-prefix_sum[i+1]) // (n-i-1)) if i<n-1 else 0
            if (abs(last - first) < min_avg):
                ans = i
                min_avg = abs(last - first)
        
        return ans
