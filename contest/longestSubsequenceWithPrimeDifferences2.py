class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)

        @cache
        def is_prime(num):
            if num < 2:
                return False

            if num%2 == 0:
                return num == 2

            for divisor in range(3, isqrt(num)+1, 2):
                if num % divisor == 0:
                    return False

            return True
           
            
        @cache
        def dp(i):
            ans = 0
            for j in range(i+1, n):
                if is_prime(abs(nums[j] - nums[i])):
                    ans = max(ans, 1+dp(j))

            return ans

        return max(dp(i)+1 for i in range(n))
                
