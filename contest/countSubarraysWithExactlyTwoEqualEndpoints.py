class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        cnt = Counter(nums)
        ans = 0
        
        for _, times in cnt.items():
            if times==2:
                ans += 1
            elif times>2:
                ans += times-1

        return ans
