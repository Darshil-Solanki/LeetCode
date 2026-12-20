class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        rem_ch = defaultdict(int)
        
        for i in range(len(chars)):
            rem_ch[chars[i]] = limits[i]

        ans = 0
        for c in word:
            if rem_ch[c]:
                rem_ch[c] -= 1
                ans += 1

        return ans
