class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        digit_sum_idx = defaultdict(list)

        def get_digit_sum(num):
            return sum(map(int, list(str(num))))
            
        for i, num in enumerate(nums):
            digit_sum = get_digit_sum(num)
            digit_sum_idx[digit_sum].append(i)

        ans = 0
        for _, indices in digit_sum_idx.items():
            n = len(indices)
            for i, idx in enumerate(indices):
                pos = bisect_left(indices, idx+d)
                ans += n-pos

        return ans
