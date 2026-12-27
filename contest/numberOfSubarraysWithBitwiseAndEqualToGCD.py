class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        ans = 0
        prev = []

        for num in nums:
            curr = [(num, num, 1)]

            for g, and_val, cnt in prev:
                pair = (gcd(g, num), and_val & num)
                
                if curr[-1][:2] == pair:
                    old_g, old_and, old_cnt = curr[-1]
                    curr[-1] = (old_g, old_and, old_cnt + cnt)
                else:
                    curr.append((*pair, cnt))

            ans += sum(cnt for g, and_val, cnt in curr if g == and_val)
            prev = curr

        return ans
