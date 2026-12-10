class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        position = {}

        for i, num in enumerate(nums):
            position[num] = i

        for num, cnum in operations:
            pos = position[num]
            nums[pos] = cnum
            position[cnum] = pos

        return nums
