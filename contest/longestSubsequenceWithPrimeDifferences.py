primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
prime_set = set(primes)
       
class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        
        @cache
        def dp(i):
            if i>=n:
                return 0
            
            ans = 0
            for j in range(i+1, n):
                if j-i in prime_set:
                    ans = max(ans, 1+dp(j))

            return ans

        return dp(0)+1
