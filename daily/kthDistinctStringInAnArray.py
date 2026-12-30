class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        cnt = Counter(arr)
        i = 0

        for c in arr:
            if cnt[c] == 1:
                i += 1
            if i == k:
                return c
        
        return ""
