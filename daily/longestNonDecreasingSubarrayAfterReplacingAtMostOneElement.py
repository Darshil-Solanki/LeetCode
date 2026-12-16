class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        i = 0
        ans = 0
        prev_segment = 0

        while i < n:
            j = i
            while j + 1 < n and nums[j] <= nums[j+1]:
                j += 1
            
            length = j - i + 1
            ans = max(ans, min(n, length + 1))

            if i > 0 and (prev_segment == 1 or length == 1 or nums[i-2] <= nums[i]
                            or nums[i - 1] <= nums[i + 1]
                        ):
                ans = max(ans, prev_segment + length)

            prev_segment = length
            i = j + 1

        return ans
