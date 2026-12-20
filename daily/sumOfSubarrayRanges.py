class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        stack = []

        for right in range(n+1):
            while stack and (right == n or nums[stack[-1]] >= nums[right]):
                mid = stack.pop()
                left = -1 if not stack else stack[-1]
                ans -= nums[mid] * (mid-left) * (right-mid)
            stack.append(right)
        
        stack = []
        for right in range(n+1):
            while stack and (right == n or nums[stack[-1]] <= nums[right]):
                mid = stack.pop()
                left = -1 if not stack else stack[-1]
                ans += nums[mid] * (mid-left) * (right-mid)
            stack.append(right)

        return ans

        # for i in range(n):
        #     mx, mn = float("-inf"), float("inf")
        #     for j in range(i, n):
        #         mx, mn = max(mx, nums[j]), min(mn, nums[j])
        #         ans += mx-mn
        
        # return ans
