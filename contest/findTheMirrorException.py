class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        num_set = set(nums)
        
        for num in nums:
            rev_num = int(str(num)[::-1])
            if rev_num not in num_set:
                return num

        return -1 
