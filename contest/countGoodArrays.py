class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        MOD = 1_000_000_007
        n = len(nums)
        prev = [0]*101

        for num in range(1, nums[0]+1):
            prev[num] = 1
            
        for i in range(1, n):
            curr = [0]*101
            for j in range(1, nums[i]+1):
                curr[j] += (prev[j] + prev[j-1] + (prev[j+1] if j+1 < 101 else 0)) % MOD

            prev = curr
            
        return sum(prev) % MOD
