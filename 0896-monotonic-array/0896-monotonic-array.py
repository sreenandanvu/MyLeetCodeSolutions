class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        is_inc=True
        is_dec=True
        for i in range(1,len(nums)):
            if nums[i]<nums[i-1]:
                is_inc=False
            if nums[i]>nums[i-1]:
                is_dec=False
        return is_inc or is_dec
