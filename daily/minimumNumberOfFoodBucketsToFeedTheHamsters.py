class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        i = ans = 0

        while i < n:
            if hamsters[i] == "H":
                if i < n-1 and hamsters[i+1] == ".":
                    ans += 1
                    i += 2
                elif i > 0 and hamsters[i-1] == ".":
                    ans += 1
                else:
                    return -1
            i += 1
        
        return ans
