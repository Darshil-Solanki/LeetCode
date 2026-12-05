class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        time = 0
        numChildren += 1
        
        while numChildren>0:
            numChildren -= 8
            if numChildren<1:
                return time
            numAdults -= 4
            if numAdults < 0:
                numChildren += numAdults
                numAdults = 0
            if numChildren<1:
                return time

            time += 5
