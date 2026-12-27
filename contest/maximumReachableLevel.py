class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while x < 100 and t>0:
            if x<70:
                if t < fastRate:
                    break
                t -= fastRate
            else:
                if t < slowRate:
                    break
                t -= slowRate
            x += 1

        return x
