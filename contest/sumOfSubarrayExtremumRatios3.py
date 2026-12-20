class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        total = 0
        k = 0
        prev = -1

        for num in nums:
            k = k+1 if num == prev else 1
            total += k
            prev = num

        return total
