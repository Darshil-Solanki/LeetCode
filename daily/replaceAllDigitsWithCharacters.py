class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        ans = []

        def shift(c, times):
            return chr(97 + ((ord(c)-97 + times) % 26))

        for i, c in enumerate(s):
            if i % 2 == 0:
                ans.append(c)
                continue
            ans.append(shift(s[i-1], int(c)))
        
        return "".join(ans)
