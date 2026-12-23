class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        ans = 0
        n = len(s)

        for i in range(n):
            j = ord(s[i]) - 97
            ans += (i - last[j]) * (n - i)
            last[j] = i
        
        return ans
