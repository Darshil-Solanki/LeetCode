class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        i = 0

        for word in words:
            for c in word:
                if i<n and s[i] == c:
                    i += 1
                    continue
                return False
            
            if i == n:
                return True
        
        return False
