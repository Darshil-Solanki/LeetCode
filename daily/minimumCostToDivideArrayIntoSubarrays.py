class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        num_prefix, cost_prefix = [0], [0]
        n = len(nums)

        for num in nums:
            num_prefix.append(num_prefix[-1] + num)
        
        for c in cost:
            cost_prefix.append(cost_prefix[-1] + c)
        
        dp = [0] * (n + 1)
        for i in range(1, n+1):
            dp[i] = min(
                dp[j] + num_prefix[i] * (cost_prefix[i] - cost_prefix[j]) + k * (cost_prefix[n] - cost_prefix[j])
                for j in range(i)
            )

        return dp[n]
