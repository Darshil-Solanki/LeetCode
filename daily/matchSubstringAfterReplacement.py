class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        replacements = defaultdict(set)

        for ch, cch in mappings:
            replacements[ch].add(cch)
        
        i, n, m = 0, len(s), len(sub)
        while i<n:
            ci = i
            j = 0
            while ci<n and j<m and (s[ci] == sub[j] or s[ci] in replacements[sub[j]]):
                ci += 1
                j += 1
                if j == m:
                    return True
            i += 1
        
        return False
