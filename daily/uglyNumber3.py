class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lab = lcm(a, b)
        lac = lcm(a, c)
        lbc = lcm(b, c)
        labc = lcm(lab, c)

        def check(x):
            return (
                x // a
                + x // b
                + x // c
                - x // lab
                - x // lac
                - x // lbc
                + x // labc
            ) >= n

        left, right = 1, 2 * 1_000_000_000
        while left < right:
            mid = (left + right) // 2
            if check(mid):
                right = mid
            else:
                left = mid + 1
        
        return left
