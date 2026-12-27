class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        s_indices = defaultdict(list)
        t_indices = defaultdict(list)
        n = len(s)

        for i in range(n):
            s_indices[s[i]].append(i)
            t_indices[t[i]].append(i)

        ans = 0
        for c in s_indices:
            for a, b in zip(s_indices[c], t_indices[c]):
                ans += abs(a-b)

        return ans
