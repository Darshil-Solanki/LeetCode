class Solution:
    def secondHighest(self, s: str) -> int:
        first, second = "", ""
        for c in s:
            if c.isdigit():
                if c>first:
                    first, second = c, first
                if second<c<first:
                    second = c
        
        return -1 if not second else int(second)
