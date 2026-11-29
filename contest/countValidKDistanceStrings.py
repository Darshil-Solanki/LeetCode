class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        return ((25 ** (n-k)) * (26 ** k)) % 1_000_000_007
